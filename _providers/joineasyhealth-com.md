---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API referenced on the Easyhealth website.
  name: Easyhealth API
  slug: easyhealth-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/joineasyhealth-com/hosts/joineasyhealth-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joineasyhealth-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/joineasyhealth-com/vendors/joineasyhealth-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joineasyhealth-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.easyhealth.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://www.easyhealth.com/signup-3/thank-you
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.easyhealth.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.easyhealth.com/team
- group: auth
  href: https://artifacts.apis.io/joineasyhealth-com/security/joineasyhealth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joineasyhealth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joineasyhealth.com/
- group: commercial
  href: https://artifacts.apis.io/joineasyhealth-com/terms/joineasyhealth-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/joineasyhealth-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/joineasyhealth-com/privacy/joineasyhealth-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/joineasyhealth-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/joineasyhealth-com/eligibility/joineasyhealth-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/joineasyhealth-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/joineasyhealth-com/ai-preferences/joineasyhealth-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/joineasyhealth-com-ai-preferences.yml
coverage:
  checked: '2026-10-29'
  detail: The provider's public website contains human‑readable documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other spec.
  evidence:
  - status: 200
    url: https://www.easyhealth.com/contact-2-0
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: 'EasyHealth delivers better health outcomes for the 100M+ members on government sponsored insurance. Empowering healthy communities through proactive care in collaboration with health plans and provider groups. Focused on clinical excellence to engage members where they want to receive care: in the home, in the clinic, and through virtual health.'
image: https://cdn.prod.website-files.com/6514a9a971576f72d272d996/6514ad5aa20ba62ec4a8bf8b_61279c03c148106e7fe5f4d9_social%20sharing%20card.jpg
layout: provider
modified: '2026-10-28'
name: Easyhealth
nav: Providers
network: true
overview: 'Easyhealth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Healthcare, Software-as-a-Service, and Insurance.


  Easyhealth''s developer surface includes signup flow and 11 more developer resources.'
plans:
- name: Easyhealth Plans Pricing
  plan_count: 0
  slug: joineasyhealth-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Easyhealth Rate Limits
  slug: joineasyhealth-com-rate-limits
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.44
  coverage:
    artifact_dirs: 25
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joineasyhealth-com/joineasyhealth-com-2026-11-03T134211.png
security:
- kind: authentication
  name: Easyhealth Authentication
  slug: joineasyhealth-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Easyhealth Domain Security
  slug: joineasyhealth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: joineasyhealth-com
tags:
- Health
- Healthcare
- Software-as-a-Service
- Insurance
website: https://www.joineasyhealth.com/
---
