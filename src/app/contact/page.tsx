import type { Metadata } from "next";
import { Button } from "@/components/ui/Button";

export const metadata: Metadata = {
  title: "Contact | Aphrodite Beauty Lounge",
  description:
    "Get in touch with Aphrodite Beauty Lounge to book an appointment, ask about services, or just say hello.",
};

const hours = [
  { day: "Monday – Saturday", time: "10:00 AM – 7:00 PM" },
  { day: "Sunday", time: "Closed" },
];

export default function ContactPage() {
  return (
    <>
      {/* Hero */}
      <section
        className="relative pt-40 pb-20 marble-bg overflow-hidden"
        aria-label="Contact hero"
      >
        <div
          className="absolute inset-0 pointer-events-none"
          aria-hidden="true"
          style={{
            background:
              "radial-gradient(ellipse 70% 50% at 50% 40%, rgba(249,196,210,0.22) 0%, transparent 70%)",
          }}
        />
        <div className="relative max-w-3xl mx-auto px-6 text-center">
          <p className="font-[family-name:var(--font-great-vibes)] text-3xl text-[#c9a96e] mb-3">
            Say Hello
          </p>
          <h1 className="font-[family-name:var(--font-playfair)] text-5xl md:text-6xl text-[#3d1520] leading-tight mb-6">
            Let&apos;s Connect
          </h1>
          <div className="flex items-center justify-center gap-3">
            <div className="h-px w-16 bg-[#c9a96e]/40" />
            <div className="w-1.5 h-1.5 rounded-full bg-[#c9a96e]" />
            <div className="h-px w-16 bg-[#c9a96e]/40" />
          </div>
        </div>
      </section>

      {/* Main Content */}
      <section
        className="section-padding bg-[#fbf3ee]"
        aria-label="Contact details"
      >
        <div className="max-w-6xl mx-auto px-6 lg:px-10">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-16">
            {/* Contact Info */}
            <div>
              <h2 className="font-[family-name:var(--font-playfair)] text-3xl text-[#3d1520] mb-8">
                Book an Appointment
              </h2>

              <p className="font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/70 leading-relaxed mb-8">
                Ready to treat yourself? Reach out via Facebook Messenger for
                the quickest response, or send us a message through the form and
                we&apos;ll get back to you promptly.
              </p>

              {/* Booking CTA */}
              <div className="flex flex-col sm:flex-row gap-4 mb-10">
                <Button
                  href="https://www.facebook.com/aphroditebeautylounge23/"
                  external
                  size="lg"
                >
                  <svg
                    className="w-4 h-4"
                    fill="currentColor"
                    viewBox="0 0 24 24"
                    aria-hidden="true"
                  >
                    <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z" />
                  </svg>
                  Message on Facebook
                </Button>
              </div>

              {/* Hours */}
              <div className="bg-white rounded-2xl p-7 border border-[#f9c4d2]/20 shadow-sm mb-8">
                <h3 className="font-[family-name:var(--font-playfair)] text-xl text-[#3d1520] mb-5 flex items-center gap-3">
                  <div className="w-8 h-8 rounded-full bg-[#fde8ef] flex items-center justify-center shrink-0" aria-hidden="true">
                    <svg
                      className="w-4 h-4 text-[#c8748a]"
                      fill="none"
                      viewBox="0 0 24 24"
                      stroke="currentColor"
                      aria-hidden="true"
                    >
                      <path
                        strokeLinecap="round"
                        strokeLinejoin="round"
                        strokeWidth={1.5}
                        d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"
                      />
                    </svg>
                  </div>
                  Business Hours
                </h3>
                <dl className="space-y-3">
                  {hours.map(({ day, time }) => (
                    <div
                      key={day}
                      className="flex justify-between items-center border-b border-[#f9c4d2]/20 pb-3 last:border-0 last:pb-0"
                    >
                      <dt className="font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/70">
                        {day}
                      </dt>
                      <dd className="font-[family-name:var(--font-montserrat)] text-sm font-medium text-[#3d1520]">
                        {time}
                      </dd>
                    </div>
                  ))}
                </dl>
              </div>

              {/* Social */}
              <div className="flex items-center gap-4">
                <a
                  href="https://www.facebook.com/aphroditebeautylounge23/"
                  target="_blank"
                  rel="noopener noreferrer"
                  className="w-11 h-11 rounded-full bg-white border border-[#f9c4d2]/30 shadow-sm flex items-center justify-center text-[#c8748a] hover:bg-[#9b3a5c] hover:text-white hover:border-[#9b3a5c] transition-all duration-200 cursor-pointer"
                  aria-label="Follow on Facebook"
                >
                  <svg
                    className="w-4 h-4"
                    fill="currentColor"
                    viewBox="0 0 24 24"
                    aria-hidden="true"
                  >
                    <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z" />
                  </svg>
                  <span className="sr-only">Facebook</span>
                </a>
                <span className="font-[family-name:var(--font-montserrat)] text-xs text-[#3d1520]/50 tracking-wider">
                  Follow us for updates & promos
                </span>
              </div>
            </div>

            {/* Contact Form */}
            <div>
              <div className="bg-white rounded-3xl p-8 md:p-10 shadow-sm border border-[#f9c4d2]/20">
                <h2 className="font-[family-name:var(--font-playfair)] text-2xl text-[#3d1520] mb-2">
                  Send a Message
                </h2>
                <p className="font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/50 mb-8 tracking-wide">
                  We&apos;ll get back to you within 24 hours.
                </p>

                <form
                  className="space-y-5"
                  aria-label="Contact form"
                  /* Form submissions require a server action or API route.
                     Connect to a backend endpoint when deploying. */
                >
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-5">
                    <div>
                      <label
                        htmlFor="first-name"
                        className="block font-[family-name:var(--font-montserrat)] text-[10px] tracking-[0.2em] uppercase text-[#3d1520]/60 mb-2"
                      >
                        First Name
                      </label>
                      <input
                        id="first-name"
                        name="firstName"
                        type="text"
                        required
                        autoComplete="given-name"
                        className="w-full rounded-xl border border-[#f9c4d2]/40 bg-[#fdfaf8] px-4 py-3 font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520] placeholder:text-[#3d1520]/30 focus:outline-none focus:border-[#c9a96e] focus:ring-1 focus:ring-[#c9a96e] transition-colors duration-200"
                        placeholder="Maria"
                      />
                    </div>
                    <div>
                      <label
                        htmlFor="last-name"
                        className="block font-[family-name:var(--font-montserrat)] text-[10px] tracking-[0.2em] uppercase text-[#3d1520]/60 mb-2"
                      >
                        Last Name
                      </label>
                      <input
                        id="last-name"
                        name="lastName"
                        type="text"
                        required
                        autoComplete="family-name"
                        className="w-full rounded-xl border border-[#f9c4d2]/40 bg-[#fdfaf8] px-4 py-3 font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520] placeholder:text-[#3d1520]/30 focus:outline-none focus:border-[#c9a96e] focus:ring-1 focus:ring-[#c9a96e] transition-colors duration-200"
                        placeholder="Santos"
                      />
                    </div>
                  </div>

                  <div>
                    <label
                      htmlFor="email"
                      className="block font-[family-name:var(--font-montserrat)] text-[10px] tracking-[0.2em] uppercase text-[#3d1520]/60 mb-2"
                    >
                      Email
                    </label>
                    <input
                      id="email"
                      name="email"
                      type="email"
                      required
                      autoComplete="email"
                      className="w-full rounded-xl border border-[#f9c4d2]/40 bg-[#fdfaf8] px-4 py-3 font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520] placeholder:text-[#3d1520]/30 focus:outline-none focus:border-[#c9a96e] focus:ring-1 focus:ring-[#c9a96e] transition-colors duration-200"
                      placeholder="maria@email.com"
                    />
                  </div>

                  <div>
                    <label
                      htmlFor="service"
                      className="block font-[family-name:var(--font-montserrat)] text-[10px] tracking-[0.2em] uppercase text-[#3d1520]/60 mb-2"
                    >
                      Service Interested In
                    </label>
                    <select
                      id="service"
                      name="service"
                      className="w-full rounded-xl border border-[#f9c4d2]/40 bg-[#fdfaf8] px-4 py-3 font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520] focus:outline-none focus:border-[#c9a96e] focus:ring-1 focus:ring-[#c9a96e] transition-colors duration-200 cursor-pointer"
                    >
                      <option value="">Select a service...</option>
                      <option value="lashes">Lash Extensions</option>
                      <option value="nails">Nail Artistry</option>
                      <option value="waxing">Waxing</option>
                      <option value="facials">Facial Treatments</option>
                      <option value="other">Other / Just saying hi</option>
                    </select>
                  </div>

                  <div>
                    <label
                      htmlFor="message"
                      className="block font-[family-name:var(--font-montserrat)] text-[10px] tracking-[0.2em] uppercase text-[#3d1520]/60 mb-2"
                    >
                      Message
                    </label>
                    <textarea
                      id="message"
                      name="message"
                      rows={4}
                      required
                      className="w-full rounded-xl border border-[#f9c4d2]/40 bg-[#fdfaf8] px-4 py-3 font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520] placeholder:text-[#3d1520]/30 focus:outline-none focus:border-[#c9a96e] focus:ring-1 focus:ring-[#c9a96e] transition-colors duration-200 resize-none"
                      placeholder="Tell us what you'd like to book or ask..."
                    />
                  </div>

                  <Button type="submit" size="lg" className="w-full">
                    Send Message
                  </Button>
                </form>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Location Section */}
      <section className="section-padding bg-[#fbf3ee]" aria-label="Our location">
        <div className="max-w-6xl mx-auto px-6 lg:px-10">
          {/* Heading */}
          <div className="text-center mb-12">
            <p className="font-[family-name:var(--font-great-vibes)] text-2xl text-[#c9a96e] mb-2">
              Find Us
            </p>
            <h2 className="font-[family-name:var(--font-playfair)] text-4xl text-[#3d1520]">
              Visit Our Lounge
            </h2>
            <div className="flex items-center justify-center gap-3 mt-4">
              <div className="h-px w-16 bg-[#c9a96e]/40" />
              <div className="w-1.5 h-1.5 rounded-full bg-[#c9a96e]" />
              <div className="h-px w-16 bg-[#c9a96e]/40" />
            </div>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 items-stretch">
            {/* Location card */}
            <div className="bg-white rounded-2xl p-8 border border-[#f9c4d2]/20 shadow-sm flex flex-col gap-6">
              <div>
                <p className="font-[family-name:var(--font-great-vibes)] text-2xl text-[#c9a96e] leading-none mb-1">
                  Aphrodite
                </p>
                <p className="font-[family-name:var(--font-montserrat)] text-[9px] tracking-[0.3em] uppercase text-[#9b3a5c]">
                  Beauty Lounge
                </p>
              </div>

              <div className="space-y-4">
                <div className="flex items-start gap-3">
                  <div className="w-8 h-8 rounded-full bg-[#fde8ef] flex items-center justify-center shrink-0 mt-0.5">
                    <svg className="w-4 h-4 text-[#c8748a]" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                    </svg>
                  </div>
                  <div>
                    <p className="font-[family-name:var(--font-montserrat)] text-[10px] tracking-[0.2em] uppercase text-[#9b3a5c] mb-1">Address</p>
                    <a
                      href="https://maps.app.goo.gl/DRcfgdFQGqph8DUZA"
                      target="_blank"
                      rel="noopener noreferrer"
                      className="font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/70 hover:text-[#c9a96e] transition-colors duration-200 cursor-pointer leading-relaxed block mb-3"
                    >
                      Aphrodite Beauty Lounge
                      <br />EJR Bldg 2, 2nd Floor, Marcos Ave
                      <br />Palamis, Alaminos City, Pangasinan
                    </a>
                    <p className="font-[family-name:var(--font-montserrat)] text-[10px] tracking-[0.2em] uppercase text-[#9b3a5c] mb-1">Landmarks</p>
                    <p className="font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/70 leading-relaxed">
                      Near Celia&apos;s Cafe, BIR, Producers Bank, Quadro, and Guanzon Suzuki
                    </p>
                  </div>
                </div>

                <div className="flex items-start gap-3">
                  <div className="w-8 h-8 rounded-full bg-[#fde8ef] flex items-center justify-center shrink-0 mt-0.5">
                    <svg className="w-4 h-4 text-[#c8748a]" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                    </svg>
                  </div>
                  <div>
                    <p className="font-[family-name:var(--font-montserrat)] text-[10px] tracking-[0.2em] uppercase text-[#9b3a5c] mb-1">Hours</p>
                    <p className="font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/70 leading-relaxed">
                      Mon – Sat: 10:00 AM – 7:00 PM
                      <br />
                      <span className="text-[#3d1520]/40">Sunday: Closed</span>
                    </p>
                  </div>
                </div>

                <div className="flex items-start gap-3">
                  <div className="w-8 h-8 rounded-full bg-[#fde8ef] flex items-center justify-center shrink-0 mt-0.5">
                    <svg className="w-4 h-4 text-[#c8748a]" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true">
                      <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z" />
                    </svg>
                  </div>
                  <div>
                    <p className="font-[family-name:var(--font-montserrat)] text-[10px] tracking-[0.2em] uppercase text-[#9b3a5c] mb-1">Social</p>
                    <a
                      href="https://www.facebook.com/aphroditebeautylounge23/"
                      target="_blank"
                      rel="noopener noreferrer"
                      className="font-[family-name:var(--font-montserrat)] text-sm text-[#3d1520]/70 hover:text-[#c9a96e] transition-colors duration-200 cursor-pointer"
                    >
                      @aphroditebeautylounge23
                    </a>
                  </div>
                </div>
              </div>

              <a
                href="https://maps.app.goo.gl/DRcfgdFQGqph8DUZA"
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center justify-center gap-2 w-full px-6 py-3 bg-[#c9a96e] text-[#3d1520] font-[family-name:var(--font-montserrat)] text-xs tracking-[0.2em] uppercase rounded-full hover:bg-[#b8914a] transition-colors duration-200 cursor-pointer"
              >
                Get Directions
                <svg className="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
                </svg>
              </a>
            </div>

            {/* Map — styled frame */}
            <div className="lg:col-span-2 rounded-2xl overflow-hidden shadow-sm border border-[#f9c4d2]/20 min-h-[420px]">
              <iframe
                src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3832.444500635462!2d119.97321107513751!3d16.146011984544657!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3393dd8538dfb74d%3A0x827982393a64cc25!2sAphrodite%20Beauty%20Lounge!5e0!3m2!1sen!2sph!4v1777663417763!5m2!1sen!2sph"
                width="100%"
                height="100%"
                style={{ border: 0, display: "block" }}
                allowFullScreen
                loading="lazy"
                referrerPolicy="no-referrer-when-downgrade"
                title="Aphrodite Beauty Lounge location on Google Maps"
              />
            </div>
          </div>
        </div>
      </section>
    </>
  );
}
