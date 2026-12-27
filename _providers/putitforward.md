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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.putitforward.com/
- group: auth
  href: https://artifacts.apis.io/putitforward/security/putitforward-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/putitforward-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/putitforward/hosts/putitforward-hosts.yml
  title: ''
  type: Hosts
  url: hosts/putitforward-hosts.yml
- group: auth
  href: https://artifacts.apis.io/putitforward/security/putitforward-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/putitforward-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/putitforward/security/putitforward-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/putitforward-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/putitforward/security/putitforward-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/putitforward-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://putitforward.com/
- group: company
  title: ''
  type: Blog
  url: https://www.putitforward.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.putitforward.com/platform/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.putitforward.com/platform/about/pricing
- group: other
  href: https://artifacts.apis.io/putitforward/compliance/putitforward-compliance.yml
  title: ''
  type: Attestations
  url: compliance/putitforward-compliance.yml
coverage:
  checked: '2026-10-21'
  detail: The documentation site renders pages via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.putitforward.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-21'
description: Put it Forward provides governed decision execution and enterprise automation solutions. Their platform enables organizations to integrate data, automate processes, and apply predictive analytics across functions such as marketing, sales, finance, and IT. By offering a suite of components—including data integration, process automation, process mining, and AI‑driven analytics—Put it Forward helps enterprises streamline operations, improve decision‑making, and accelerate digital transformation. The company focuses on compliance, AI governance, and delivering measurable business outcomes through a unified automation ecosystem.
image: https://www.putitforward.com/images/home-images/Put-It-Forward-Intelligent-Automation-Platform-Main-Image.webp
layout: provider
modified: '2026-10-21'
name: Put it Forward
nav: Providers
network: true
overview: 'Put it Forward is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, Artificial Intelligence, Enterprise, and Integration.


  Put it Forward''s developer surface includes engineering blog, documentation, pricing, and 8 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 8.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/putitforward/putitforward-2026-11-03T141732.png
security:
- kind: domain-security
  name: Put it Forward Domain Security
  slug: putitforward-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Put it Forward Vulnerability Disclosure
  slug: putitforward-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Put it Forward Trust Center
  slug: putitforward-trust-center
  summary_line: SOC 2, ISO 27001
slug: putitforward
tags:
- Company
- Automation
- Artificial Intelligence
- Enterprise
- Integration
website: https://putitforward.com/
---
