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
- description: HOPPR provides AI services for medical imaging, offering a secure environment for model development and validation.
  name: HOPPR API
  slug: hoppr-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.hoppr.ai/security/
- group: auth
  title: ''
  type: Security
  url: https://www.hoppr.ai/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.hoppr.ai/news/
- group: auth
  href: https://artifacts.apis.io/hoppr/security/hoppr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hoppr-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/hoppr/well-known/hoppr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hoppr-well-known.yml
- group: other
  href: https://artifacts.apis.io/hoppr/hosts/hoppr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hoppr-hosts.yml
- group: other
  href: https://artifacts.apis.io/hoppr/vendors/hoppr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hoppr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hoppr/security/hoppr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hoppr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hoppr.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.hoppr.ai/about-us/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hoppr.ai/presto-agent/
- group: operate
  title: ''
  type: Support
  url: https://www.hoppr.ai/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.hoppr.ai/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hoppr.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hoppr.ai/terms-and-conditions/
coverage:
  checked: '2026-12-18'
  detail: Hoppr provides no public API documentation or spec endpoints; attempts to fetch https://hoppr.com and https://docs.hoppr.com failed.
  evidence:
  - status: null
    url: https://hoppr.com
  - status: null
    url: https://docs.hoppr.com
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: HOPPR provides AI services for medical imaging, offering a secure environment for model development and validation. Founded by practicing radiologists and engineers, HOPPR addresses fragmented data, privacy constraints, and high costs of compliant AI systems. The platform delivers traceability, data provenance, and responsible use, enabling innovators to develop, fine‑tune, and validate imaging AI with built‑in quality management and regulatory alignment.
image: https://www.hoppr.ai/wp-content/uploads/2026/06/Layer-2.png
layout: provider
modified: '2026-12-03'
name: HOPPR
nav: Providers
network: true
overview: 'HOPPR is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Medical Imaging, Healthcare, and Platform.


  HOPPR''s developer surface includes documentation, getting-started guide, support, engineering blog, and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 12.1
      score: 20.1
      weight: 0.15
    base: 18.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.87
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
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 19.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hoppr/hoppr-2026-12-08T215039.png
security:
- kind: domain-security
  name: HOPPR Domain Security
  slug: hoppr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: HOPPR Trust Center
  slug: hoppr-trust-center
  summary_line: SOC 2
slug: hoppr
tags:
- Company
- Artificial Intelligence
- Medical Imaging
- Healthcare
- Platform
website: https://www.hoppr.ai
---
