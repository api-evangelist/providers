---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.trytrueclaim.com/
- group: auth
  href: https://artifacts.apis.io/trueclaim/security/trueclaim-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trueclaim-trust-center.yml
- group: design
  href: https://artifacts.apis.io/trueclaim/conformance/trueclaim-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trueclaim-conformance.yml
- group: other
  href: https://artifacts.apis.io/trueclaim/hosts/trueclaim-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trueclaim-hosts.yml
- group: other
  href: https://artifacts.apis.io/trueclaim/vendors/trueclaim-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trueclaim-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trytrueclaim.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trytrueclaim.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/trueclaim/security/trueclaim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trueclaim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trytrueclaim.com
- group: start
  title: ''
  type: Login
  url: https://app.trytrueclaim.com/
- group: company
  title: ''
  type: Blog
  url: https://www.trytrueclaim.com/resources
- group: operate
  title: ''
  type: Support
  url: https://www.trytrueclaim.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trytrueclaim/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.trytrueclaim.com/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: TrueClaim sells AI-native health plan administration (TPA) through a sign-in admin dashboard and a provider claim-status portal; its site links no developer docs or API reference, and the only API host observed, api.trytrueclaim.com, answers 401 "Not authenticated" on every path including its root and well-known discovery paths.
  evidence:
  - status: 200
    url: https://www.trytrueclaim.com
  - status: 200
    url: https://provider.trytrueclaim.com/
  - status: 401
    url: https://api.trytrueclaim.com/
  - status: 401
    url: https://api.trytrueclaim.com/mcp
  - status: 404
    url: https://www.trytrueclaim.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: TrueClaim provides AI‑native health plan administration services that automate claim processing, error detection, and care gap identification. It serves existing and new health plans, employers, and providers, offering real‑time dashboards, customizable plan design, and concierge‑level support while maintaining SOC II Type II and HIPAA compliance.
layout: provider
modified: '2026-12-24'
name: TrueClaim
nav: Providers
network: true
overview: 'TrueClaim is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health Plan Administration, Claims Processing, AI Services, Provider Solutions, and Data Security.


  TrueClaim''s developer surface includes engineering blog, support, and 12 more developer resources.'
plans:
- name: TrueClaim Plans Pricing
  plan_count: 0
  slug: trueclaim-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: TrueClaim Rate Limits
  slug: trueclaim-rate-limits
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 12.1
      score: 18.2
      weight: 0.15
    base: 16.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TrueClaim Domain Security
  slug: trueclaim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: TrueClaim Trust Center
  slug: trueclaim-trust-center
  summary_line: SOC 2 Type 2, HIPAA
slug: trueclaim
tags:
- Health Plan Administration
- Claims Processing
- AI Services
- Provider Solutions
- Data Security
website: https://www.trytrueclaim.com
---
