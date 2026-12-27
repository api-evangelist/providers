---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: First-party backend API for the Sollis Health Member Portal (mp.sollishealth.com), the members-only web application used to book appointments, view records and manage membership. Authentication is Mic
  name: Sollis Health Member Portal API
  slug: member-portal-api
- description: First-party backend API for the Sollis Health Navigator Dashboard (navigator.sollishealth.com), the internal clinical and care-coordination console used by Sollis staff. Exposes versioned resource pat
  name: Sollis Health Navigator API
  slug: navigator-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/sollis-health/hosts/sollis-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sollis-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/sollis-health/vendors/sollis-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sollis-health-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.sollishealth.com/leadership
- group: auth
  href: https://artifacts.apis.io/sollis-health/security/sollis-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sollis-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sollishealth.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/sollis-health-stock
- group: start
  title: ''
  type: SignUp
  url: https://www.sollishealth.com/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sollishealth.com/membership
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sollishealth.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sollishealth.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.sollishealth.com/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.sollishealth.com/faqs
- group: company
  title: ''
  type: Blog
  url: https://www.sollishealth.com/blog
- group: company
  title: ''
  type: Press
  url: https://www.sollishealth.com/press
- group: company
  title: ''
  type: Careers
  url: https://job-boards.greenhouse.io/sollishealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sollishealth
- group: agent
  href: https://artifacts.apis.io/sollis-health/llms/sollis-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sollis-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/sollis-health/well-known/sollis-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sollis-health-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sollis-health/authentication/sollis-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sollis-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sollis-health/scopes/sollis-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sollis-health-scopes.yml
- group: design
  href: https://artifacts.apis.io/sollis-health/conformance/sollis-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sollis-health-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/sollis-health/terms/sollis-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sollis-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sollis-health/privacy/sollis-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sollis-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sollis-health/eligibility/sollis-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sollis-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sollis-health/ai-preferences/sollis-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sollis-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sollis-health/data-license/sollis-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sollis-health-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: OpenAPI endpoint returned HTML SPA page instead of a spec, showing docs are JavaScript-rendered and not machine-readable.
  evidence:
  - status: 200
    url: https://navigator.sollishealth.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-08-05'
description: Sollis Health is a members-only concierge medicine and 24/7 private emergency care company operating staffed medical centers in New York and the Hamptons, Southern and Northern California, and South Florida. Membership provides unlimited access to emergency-trained physicians, on-site imaging and laboratory diagnostics, house calls, virtual visits, travel medicine, specialist coordination, care navigation and patient advocacy. Sollis is a membership service rather than insurance, and it complements rather than replaces a member's existing clinicians. Individual, family, pediatric and corporate memberships are sold, along with a Platinum tier and bespoke employer plans. Sollis operates its own member-facing software — a Member Portal and an internal Navigator clinical dashboard — backed by first-party APIs secured with Microsoft Entra External ID (Azure AD B2C); those APIs are not published as a public developer program.
image: https://content.sollishealth.com/images/sollis_logo.png
layout: provider
modified: '2026-08-05'
name: Sollis Health
nav: Providers
network: true
overview: 'Sollis Health is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Concierge Medicine, and Urgent Care.


  Sollis Health''s developer surface includes signup flow, pricing, support, FAQ, engineering blog, authentication, and 20 more developer resources.'
random_paper: 17
scopes:
- name: Sollis Health Scopes
  scope_count: 2
  slug: sollis-health-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 12.1
      score: 25.0
      weight: 0.15
    base: 23.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.74
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 76.8
    operational_transparency: 0.0
  previous_composite: 25.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sollis-health/sollis-health-2026-09-02T160123.png
security:
- kind: authentication
  name: Sollis Health Authentication
  slug: sollis-health-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Sollis Health Domain Security
  slug: sollis-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sollis-health
tags:
- Company
- Health
- Healthcare
- Concierge Medicine
- Urgent Care
- Emergency Care
- Membership
- Telehealth
- HIPAA
website: https://www.sollishealth.com/
---
