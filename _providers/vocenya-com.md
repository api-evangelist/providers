---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
api_count: 1
apis:
- description: Vocenya API for managing calls, leads, bookings, chats, and webhooks.
  name: Vocenya API
  slug: vocenya-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/vocenya-com/mcp/vocenya-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/vocenya-com-hosted-mcp.yml
- group: operate
  href: https://artifacts.apis.io/vocenya-com/rate-limits/vocenya-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vocenya-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vocenya-com/plans/vocenya-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vocenya-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vocenya-com/conventions/vocenya-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vocenya-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/vocenya-com/sandbox/vocenya-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vocenya-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/vocenya-com/authentication/vocenya-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vocenya-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vocenya-com/scopes/vocenya-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vocenya-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/vocenya-com/errors/vocenya-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vocenya-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vocenya-com/conformance/vocenya-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vocenya-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vocenya-com/llms/vocenya-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vocenya-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/vocenya-com/well-known/vocenya-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vocenya-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vocenya-com/hosts/vocenya-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vocenya-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vocenya-com/vendors/vocenya-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vocenya-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vocenya.com
- group: auth
  title: ''
  type: Security
  url: https://vocenya.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://vocenya.com/changelog
- group: start
  title: ''
  type: SignUp
  url: https://vocenya.com/register
- group: auth
  href: https://artifacts.apis.io/vocenya-com/security/vocenya-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vocenya-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vocenya-com/security/vocenya-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vocenya-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vocenya.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vocenya.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://vocenya.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://vocenya.com/docs/api.json
- group: start
  title: ''
  type: GettingStarted
  url: https://vocenya.com/developers
- group: operate
  title: ''
  type: Support
  url: https://vocenya.com/contact
- group: company
  title: ''
  type: Blog
  url: https://vocenya.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://vocenya.com/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://vocenya.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vocenya.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vocenya.com/privacy
- group: commercial
  href: https://artifacts.apis.io/vocenya-com/terms/vocenya-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vocenya-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vocenya-com/privacy/vocenya-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vocenya-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vocenya-com/eligibility/vocenya-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vocenya-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vocenya-com/ai-preferences/vocenya-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vocenya-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vocenya-com/data-license/vocenya-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vocenya-com-data-license.yml
created: '2026-10-29'
description: Vocenya provides AI-powered receptionist and AI agents that answer calls, chats, and follow‑up interactions 24/7 for small businesses, with the option to involve skilled human agents when needed. Features include AI‑driven call handling, website chat, WhatsApp, outbound AI calling, appointment booking, and a talent marketplace for human support. Backed by GH Business Solutions, Vocenya offers HIPAA‑mode compliance and integrates with existing phone numbers.
finops:
- has_sources: true
  method: derived
  name: vocenya-com Finops
  primary_unit: subscription
  service_category: ''
  slug: vocenya-com-finops
  template: false
image: https://vocenya.com/images/og-default.png
layout: provider
modified: '2026-11-09'
name: vocenya-com
nav: Providers
network: true
overview: 'vocenya-com is listed with 1 API on the [APIs.io](https://apis.io/) network: Vocenya API. Tagged areas include Artificial Intelligence, Communications, Customer Service, Automation, and Voice.


  vocenya-com''s developer surface includes sandbox, authentication, changelog, signup flow, documentation, API reference, getting-started guide, and 28 more developer resources.'
plans:
- name: vocenya-com Plans Pricing
  plan_count: 4
  slug: vocenya-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: vocenya-com Rate Limits
  slug: vocenya-com-rate-limits
scopes:
- name: vocenya-com Scopes
  scope_count: 11
  slug: vocenya-com-scopes
  summary_line: 11 scopes
screenshot: https://apis.io/screenshots/vocenya-com/vocenya-com-2026-11-03T145908.png
security:
- kind: authentication
  name: vocenya-com Authentication
  slug: vocenya-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: vocenya-com Domain Security
  slug: vocenya-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: vocenya-com Vulnerability Disclosure
  slug: vocenya-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: vocenya-com
tags:
- Artificial Intelligence
- Communications
- Customer Service
- Automation
- Voice
website: https://vocenya.com/
---
