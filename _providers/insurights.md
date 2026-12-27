---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Healthee provides AI‑powered healthcare navigation and benefits management platform.
  name: Insurights API
  slug: insurights-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://healthee.com/security/
- group: agent
  href: https://artifacts.apis.io/insurights/llms/insurights-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insurights-llms.txt
- group: agent
  href: https://artifacts.apis.io/insurights/well-known/insurights-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insurights-well-known.yml
- group: other
  href: https://artifacts.apis.io/insurights/hosts/insurights-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insurights-hosts.yml
- group: other
  href: https://artifacts.apis.io/insurights/vendors/insurights-vendors.yml
  title: ''
  type: Vendors
  url: vendors/insurights-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://healthee.com/terms_of_use/
- group: auth
  title: ''
  type: Security
  url: https://healthee.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://healthee.com/privacy_policy/
- group: company
  title: ''
  type: Newsroom
  url: https://healthee.com/news/ai-healthcare-reform/
- group: company
  title: ''
  type: Blog
  url: https://healthee.com/resources/blog/
- group: auth
  href: https://artifacts.apis.io/insurights/security/insurights-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/insurights-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/insurights/security/insurights-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/insurights-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/insurights/security/insurights-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insurights-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://healthee.com
coverage:
  checked: '2026-12-04'
  detail: Provider website is a JavaScript‑rendered SPA with no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://healthee.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Insurights, operating under the brand Healthee, provides an AI‑powered healthcare navigation platform that helps employers and benefits administrators streamline benefits enrollment, reduce costs, and improve employee experience. The service offers a virtual assistant named Zoe, plan comparison tools, AI‑driven fraud detection, and real‑time coverage answers, serving HR leaders, brokers, TPAs, and PEOs across the United States.
image: https://healthee.com/wp-content/uploads/2025/02/HERO1.png
layout: provider
modified: '2026-12-04'
name: Insurights
nav: Providers
network: true
overview: 'Insurights is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Artificial Intelligence, Benefits, Human Resources, and Insurance.


  Insurights'' developer surface includes engineering blog and 13 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 16.6
      score: 27.0
      weight: 0.15
    base: 14.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.83
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insurights/insurights-2026-12-08T220837.png
security:
- kind: domain-security
  name: Insurights Domain Security
  slug: insurights-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Insurights Vulnerability Disclosure
  slug: insurights-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Insurights Trust Center
  slug: insurights-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018, HIPAA
slug: insurights
tags:
- Healthcare
- Artificial Intelligence
- Benefits
- Human Resources
- Insurance
website: https://healthee.com
---
