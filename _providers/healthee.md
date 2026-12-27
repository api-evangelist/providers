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
- description: Healthee provides AI‑powered healthcare navigation and benefits administration APIs as described on their developer pages.
  name: Healthee API
  slug: healthee-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://healthee.com/security/
- group: design
  href: https://artifacts.apis.io/healthee/conformance/healthee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/healthee-conformance.yml
- group: agent
  href: https://artifacts.apis.io/healthee/llms/healthee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healthee-llms.txt
- group: agent
  href: https://artifacts.apis.io/healthee/well-known/healthee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/healthee-well-known.yml
- group: other
  href: https://artifacts.apis.io/healthee/hosts/healthee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healthee-hosts.yml
- group: other
  href: https://artifacts.apis.io/healthee/vendors/healthee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/healthee-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://healthee.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://healthee.com/news/ai-healthcare-reform/
- group: auth
  href: https://artifacts.apis.io/healthee/security/healthee-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/healthee-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/healthee/security/healthee-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/healthee-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/healthee/security/healthee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://healthee.com/
- group: docs
  title: ''
  type: Documentation
  url: https://healthee.com/who-we-are/about-us/
- group: start
  title: ''
  type: GettingStarted
  url: https://healthee.com/request-a-demo/
- group: operate
  title: ''
  type: Support
  url: https://healthee.com/faqs/
- group: company
  title: ''
  type: Blog
  url: https://healthee.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://healthee.com/privacy_policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://healthee.com/terms_of_use/
coverage:
  checked: '2026-12-03'
  detail: Developer portal pages load via JavaScript and no machine‑readable OpenAPI spec is publicly accessible.
  evidence:
  - status: 200
    url: https://healthee.com/developers/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: Healthee provides AI-powered healthcare navigation and benefits administration solutions for employers and employees. Their platform offers plan comparison tools, cost transparency, personalized benefit recommendations, telehealth access, medical ID management, pharmacy savings, fraud detection, and claims analytics. By leveraging AI, Healthee helps organizations reduce administrative workload, lower claims costs, and improve employee satisfaction with real-time data and virtual assistance.
image: https://healthee.com/wp-content/uploads/2025/02/HERO1.png
layout: provider
modified: '2026-12-03'
name: Healthee
nav: Providers
network: true
overview: 'Healthee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Benefits, and Navigation.


  Healthee''s developer surface includes documentation, getting-started guide, support, engineering blog, and 14 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 12.1
      score: 27.9
      weight: 0.15
    base: 21.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.94
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 23.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthee/healthee-2026-12-08T214049.png
security:
- kind: domain-security
  name: Healthee Domain Security
  slug: healthee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Healthee Vulnerability Disclosure
  slug: healthee-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Healthee Trust Center
  slug: healthee-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018, HIPAA
slug: healthee
tags:
- Company
- Artificial Intelligence
- Healthcare
- Benefits
- Navigation
website: https://healthee.com/
---
