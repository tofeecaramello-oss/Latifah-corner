import datetime
import os
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="🌴palm tree",
    page_icon="🌴",
    layout="centered",
    initial_sidebar_state="collapsed",
)

if "step" not in st.session_state:
  st.session_state.step = 1
if "customer_name" not in st.session_state:
  st.session_state.customer_name = ""
if "customer_notes" not in st.session_state:
  st.session_state.customer_notes = ""
if "last_order_summary" not in st.session_state:
  st.session_state.last_order_summary = None

FILE_PATH = "orders.csv"
HOURS_FILE_PATH = "working_hours.txt"
DEFAULT_WORKING_HOURS = "من 1 ظهراً إلى 6 مساءً"
STC_BANK_INFO = "STC Bank - تواصل مع الإدارة لتفاصيل التحويل"

ARABIC_DAYS = {
    "Monday": "الاثنين",
    "Tuesday": "الثلاثاء",
    "Wednesday": "الأربعاء",
    "Thursday": "الخميس",
    "Friday": "الجمعة",
    "Saturday": "السبت",
    "Sunday": "الأحد",
}

ACAI_TOPPINGS = [
    "فول سوداني",
    "بذور الشيا",
    "مانجا",
    "فراولة",
]


def get_working_hours():
  if os.path.exists(HOURS_FILE_PATH):
    with open(HOURS_FILE_PATH, "r", encoding="utf-8") as f:
      saved = f.read().strip()
      if saved:
        return saved
  return DEFAULT_WORKING_HOURS


def save_working_hours(new_hours):
  with open(HOURS_FILE_PATH, "w", encoding="utf-8") as f:
    f.write(new_hours.strip())


def show_image_if_exists(path, caption=None, width=240):
  if os.path.exists(path):
    st.image(path, caption=caption, width=width)


current_working_hours = get_working_hours()

with st.sidebar:
  st.header("🔐 لوحة تحكم الإدارة")
  admin_pass = st.text_input("أدخل الرقم السري:", type="password")

  if admin_pass == "1234":
    st.success("تم تسجيل الدخول بنجاح!")

    st.subheader("🕒 تعديل ساعات العمل اليوم")
    new_hours_input = st.text_input(
        "اكتب ساعات العمل (مثال: من 8 الصباح إلى 2 الظهر):",
        value=current_working_hours,
    )
    if st.button("💾 حفظ ساعات العمل"):
      if new_hours_input.strip():
        save_working_hours(new_hours_input)
        st.success("تم تحديث ساعات العمل بنجاح!")
        st.rerun()
      else:
        st.warning("الرجاء كتابة ساعات العمل أولاً.")

    st.write("---")

    if os.path.exists(FILE_PATH):
      df = pd.read_csv(FILE_PATH)
      st.subheader("📋 الطلبات الواردة:")
      st.dataframe(df)

      if not df.empty:
        csv_data = df.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            label="📥 تحميل الطلبات (Excel / CSV)",
            data=csv_data,
            file_name=f"orders_backup_{datetime.date.today()}.csv",
            mime="text/csv",
        )

        st.write("---")
        if st.button("🗑️ حذف جميع الطلبات"):
          os.remove(FILE_PATH)
          st.rerun()
    else:
      st.info("لا توجد طلبات مسجلة حتى الآن.")
  elif admin_pass:
    st.error("الرقم السري خاطئ.")

# تكبير الخط للمستخدم خصوصاً أسماء الأصناف وحقول الكميات
st.markdown(
    """
    <style>
    .stApp .main .block-container p,
    .stApp .main .block-container label,
    .stApp .main .block-container .stMarkdown,
    .stApp .main .block-container input,
    .stApp .main .block-container textarea,
    .stApp .main .block-container button,
    [data-testid="stNumberInput"] label,
    [data-testid="stNumberInput"] label p,
    [data-testid="stNumberInput"] input,
    [data-testid="stNumberInput"] button,
    [data-testid="stTextInput"] label,
    [data-testid="stTextInput"] label p,
    [data-testid="stTextArea"] label,
    [data-testid="stTextArea"] label p,
    [data-testid="stDateInput"] label,
    [data-testid="stDateInput"] label p {
        font-size: 26px !important;
        line-height: 1.45 !important;
    }
    [data-testid="stNumberInput"] label,
    [data-testid="stNumberInput"] label p {
        font-weight: 600 !important;
    }
    .stApp .main .block-container h2 {
        font-size: 40px !important;
    }
    .stApp .main .block-container h3 {
        font-size: 38px !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    "<h1 style='text-align: center;'>palm tree 🌴</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    "<p style='text-align: center; color: gray;'>شيء نظيف ومضبوط بالبيت،"
    " يغنيك عن برا ✨</p>",
    unsafe_allow_html=True,
)

st.info(f"🕒 **ساعات العمل اليوم {current_working_hours}**")

show_image_if_exists("images/banner.jpg", width=260)

st.write("---")

if st.session_state.step == 1:
  st.subheader("الخطوة 1 من 2: بيانات العميل ✌🏼")
  name = st.text_input("اسمك  💕:", value=st.session_state.customer_name)

  if st.button("التالي: اختيار المنتجات ⬅️"):
    if name.strip() == "":
      st.warning("الرجاء إدخال الاسم قبل المتابعة.")
    else:
      st.session_state.customer_name = name.strip()
      st.session_state.step = 2
      st.rerun()

elif st.session_state.step == 2:
  st.subheader(
      f"الخطوة 2 من 2: اختيار الطلبات والملاحظات لـ"
      f" {st.session_state.customer_name}"
  )

  st.write("حدد الكميات المطلوبة:")
  sea_salt_matcha_qty = st.number_input(
      "🍵 Sea Salt Matcha (السعر: ٢٠ ريال)",
      min_value=0,
      max_value=20,
      value=0,
      step=1,
  )
  classic_matcha_qty = st.number_input(
      "🍵 Classic Matcha (السعر: ٢٠ ريال)",
      min_value=0,
      max_value=20,
      value=0,
      step=1,
  )
  date_syrup_matcha_qty = st.number_input(
      "🍵 Date Syrup Matcha (السعر: ٢٠ ريال)",
      min_value=0,
      max_value=20,
      value=0,
      step=1,
  )
  najdiya_matcha_qty = st.number_input(
      "🍵 Matcha نجدية (السعر: ٢٠ ريال)",
      min_value=0,
      max_value=20,
      value=0,
      step=1,
  )
  v60_hot_qty = st.number_input(
      "☕ V60 حار (السعر: ٢٠ ريال)",
      min_value=0,
      max_value=20,
      value=0,
      step=1,
  )
  v60_iced_qty = st.number_input(
      "🧊 V60 بارد (السعر: ٢٠ ريال)",
      min_value=0,
      max_value=20,
      value=0,
      step=1,
  )
  ice_qty = st.number_input(
      "🍦 vanilla ice cream  (السعر: ١٠ ريال)",
      min_value=0,
      max_value=20,
      value=0,
      step=1,
  )
  mango_ice_qty = st.number_input(
      "🥭 mango ice cream (السعر: ١٠ ريال)",
      min_value=0,
      max_value=20,
      value=0,
      step=1,
  )
  acai_qty = st.number_input(
      "🫐 أساي (السعر: ٢٨ ريال)",
      min_value=0,
      max_value=20,
      value=0,
      step=1,
  )
  acai_toppings = []
  if acai_qty > 0:
    acai_toppings = st.multiselect(
        "اختر إضافات الأساي:",
        options=ACAI_TOPPINGS,
        default=[],
        placeholder="اختر إضافة أو أكثر...",
    )
  peanut_granola_qty = st.number_input(
      "🥜 peanut butter granola ٢٥٠ غرام (السعر: ٥٠ ريال)",
      min_value=0,
      max_value=20,
      value=0,
      step=1,
  )
  brownie_qty = st.number_input(
      "🍫  brownie للجمعات وقبلها بيوم ونص الطلب(السعر: ١١٠ ريال)",
      min_value=0,
      max_value=20,
      value=0,
      step=1,
  )
  brownie_single_qty = st.number_input(
      "🍫 brownie - لشخص (السعر: ١٠ ريال)",
      min_value=0,
      max_value=20,
      value=0,
      step=1,
  )
  show_image_if_exists(
      "images/brownie.jpg", caption="palm tree brownie", width=220
  )

  jowza_single_qty = st.number_input(
      "🥥 حلا جوزاء بارد - لشخص (السعر: ١٠ ريال)",
      min_value=0,
      max_value=20,
      value=0,
      step=1,
  )
  jowza_gathering_qty = st.number_input(
      "🥥 حلا جوزاء بارد - للجمعات وقبل بيوم الطلب (السعر: ١٥٠ ريال)",
      min_value=0,
      max_value=20,
      value=0,
      step=1,
  )
  qudrat_qadir_qty = st.number_input(
      "🍮 حلا قدرة قادر (السعر: ١٨٠ ريال)",
      min_value=0,
      max_value=20,
      value=0,
      step=1,
  )

  st.write("---")
  st.write(
      f"📅 **متى تبي طلبك يكون جاهز تقريبا؟ (ساعات العمل:"
      f" {current_working_hours})**"
  )
  col_date, col_time = st.columns(2)
  with col_date:
    selected_date = st.date_input(
        "اختر اليوم / التاريخ:",
        value=datetime.date.today(),
        min_value=datetime.date.today(),
    )
  with col_time:
    selected_time = st.text_input(
        "الوقت المناسب لك (مثلاً: 2 الظهر أو 5 العصر):",
        placeholder="اكتب الساعة أو الفترة...",
    )

  st.write("---")
  notes_label = "ملاحظات إضافية (مثل: اضافه او تعديل بالطلب):"
  notes = st.text_area(notes_label, value=st.session_state.customer_notes)

  matcha_price = 20
  v60_price = 20
  ice_price = 10
  mango_ice_price = 10
  acai_price = 28
  peanut_granola_price = 50
  brownie_price = 110
  brownie_single_price = 10
  jowza_single_price = 10
  jowza_gathering_price = 150
  qudrat_qadir_price = 180

  total_matcha_qty = (
      sea_salt_matcha_qty
      + classic_matcha_qty
      + date_syrup_matcha_qty
      + najdiya_matcha_qty
  )
  total_v60_qty = v60_hot_qty + v60_iced_qty
  total_cost = (
      (total_matcha_qty * matcha_price)
      + (total_v60_qty * v60_price)
      + (ice_qty * ice_price)
      + (mango_ice_qty * mango_ice_price)
      + (acai_qty * acai_price)
      + (peanut_granola_qty * peanut_granola_price)
      + (brownie_qty * brownie_price)
      + (brownie_single_qty * brownie_single_price)
      + (jowza_single_qty * jowza_single_price)
      + (jowza_gathering_qty * jowza_gathering_price)
      + (qudrat_qadir_qty * qudrat_qadir_price)
  )

  st.write("---")
  st.markdown(f"### 🥋 التوتال الإجمالي: **{total_cost} ريال**")

  col1, col2 = st.columns(2)
  with col1:
    if st.button("⬅️ رجوع"):
      st.session_state.customer_notes = notes
      st.session_state.step = 1
      st.rerun()

  with col2:
    if st.button("✅ تأكيد وإرسال الطلب"):
      if total_cost == 0:
        st.warning("الرجاء اختيار منتج واحد على الأقل.")
      elif selected_time.strip() == "":
        st.warning("الرجاء كتابة الوقت اللي تبي فيه الطلب.")
      else:
        st.session_state.customer_notes = notes

        order_details = []
        if sea_salt_matcha_qty > 0:
          order_details.append(f"Sea Salt Matcha ({sea_salt_matcha_qty})")
        if classic_matcha_qty > 0:
          order_details.append(f"Classic Matcha ({classic_matcha_qty})")
        if date_syrup_matcha_qty > 0:
          order_details.append(f"Date Syrup Matcha ({date_syrup_matcha_qty})")
        if najdiya_matcha_qty > 0:
          order_details.append(f"Matcha نجدية ({najdiya_matcha_qty})")
        if v60_hot_qty > 0:
          order_details.append(f"V60 حار ({v60_hot_qty})")
        if v60_iced_qty > 0:
          order_details.append(f"V60 بارد ({v60_iced_qty})")
        if ice_qty > 0:
          order_details.append(
              f"vanilla ice cream with mango ({ice_qty})"
          )
        if mango_ice_qty > 0:
          order_details.append(f"آيسكريم مانجو ({mango_ice_qty})")
        if acai_qty > 0:
          if acai_toppings:
            toppings_str = " + ".join(acai_toppings)
            order_details.append(
                f"أساي ({acai_qty}) - إضافات: {toppings_str}"
            )
          else:
            order_details.append(f"أساي ({acai_qty}) - بدون إضافات")
        if peanut_granola_qty > 0:
          order_details.append(
              f"peanut butter granola ٢٥٠ غرام ({peanut_granola_qty})"
          )
        if brownie_qty > 0:
          order_details.append(f"palm tree brownie ({brownie_qty})")
        if brownie_single_qty > 0:
          order_details.append(f"brownie - لشخص ({brownie_single_qty})")
        if jowza_single_qty > 0:
          order_details.append(
              f"حلا جوزاء بارد - لشخص ({jowza_single_qty})"
          )
        if jowza_gathering_qty > 0:
          order_details.append(
              f"حلا جوزاء بارد - للجمعات ({jowza_gathering_qty})"
          )
        if qudrat_qadir_qty > 0:
          order_details.append(f"حلا قدرة قادر ({qudrat_qadir_qty})")

        order_summary = ", ".join(order_details)

        day_en = selected_date.strftime("%A")
        day_ar = ARABIC_DAYS.get(day_en, day_en)
        delivery_schedule = f"{day_ar} ({selected_date}) - {selected_time.strip()}"

        new_data = pd.DataFrame([{
            "الاسم": st.session_state.customer_name,
            "الطلب": order_summary,
            "موعد التسليم": delivery_schedule,
            "المجموع (ريال)": total_cost,
            "ملاحظات": st.session_state.customer_notes,
            "وقت الإرسال": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        }])

        if os.path.exists(FILE_PATH):
          df_old = pd.read_csv(FILE_PATH)
          df_final = pd.concat([df_old, new_data], ignore_index=True)
        else:
          df_final = new_data

        df_final.to_csv(FILE_PATH, index=False)
        st.session_state.last_order_summary = {
            "name": st.session_state.customer_name,
            "total": total_cost,
            "details": order_summary,
            "notes": st.session_state.customer_notes,
            "schedule": delivery_schedule,
        }
        st.session_state.step = 3
        st.rerun()

elif st.session_state.step == 3:
  summary = st.session_state.last_order_summary
  st.success(" 🫶🏼!🥺تم تسجيل طلبك بفضل الله🎉 الله يجعلنا عند حسن ظنكم")
  if summary:
    note_text = (
        f" | ملاحظاتك: {summary['notes']}" if summary["notes"].strip() else ""
    )
    st.info(
        f"شكراً لكِ يا **{summary['name']}**! طلبك عبارة عن:"
        f" **{summary['details']}** | موعد الاستلام:"
        f" **{summary['schedule']}**{note_text}."
    )
    st.warning(
        f"💳 **الدفع عبر التحويل:**\n"
        f"المبلغ المطلوب: **{summary['total']} ريال**\n"
        f"بيانات التحويل: **{STC_BANK_INFO}**"
    )

  if st.button("تسجيل طلب جديد ⛳️"):
    st.session_state.customer_name = ""
    st.session_state.customer_notes = ""
    st.session_state.step = 1
    st.rerun()
