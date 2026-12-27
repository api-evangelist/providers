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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/doxai/vendors/doxai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doxai-vendors.yml
- group: design
  href: https://artifacts.apis.io/doxai/conformance/doxai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doxai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/doxai/llms/doxai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doxai-llms.txt
- group: other
  href: https://artifacts.apis.io/doxai/hosts/doxai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doxai-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.doxai.co/support/home
- group: auth
  href: https://artifacts.apis.io/doxai/security/doxai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doxai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doxai.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://doxai.co/help-centre/
- group: docs
  title: ''
  type: Documentation
  url: https://doxai.co/help-centre/
- group: company
  title: ''
  type: Blog
  url: https://doxai.co/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doxai.co/terms-and-condition/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doxai.co/privacy-policy/
coverage:
  checked: '2026-11-30'
  detail: Developer portal provides documentation but no machine‑readable API specification was found.
  evidence:
  - status: 200
    url: https://doxai.co/help-centre/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: DoxAI provides AI‑powered workflow automation solutions for enterprises, offering a modular suite of products such as Data Exchange, Asset Verification, Extract AI, Redact AI, Identity Verification, and eSignature. The platform streamlines collection, processing, and storage of documents, enhancing security, compliance, and operational efficiency for regulated industries including finance, legal, healthcare, and education.
image: https://doxai.co/wp-content/uploads/2026/09/doxai-thumbnail.jpg
layout: provider
modified: '2026-11-30'
name: DoxAI
nav: Providers
network: true
overview: 'DoxAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Workflow Automation, Document Processing, Compliance, and Enterprise.


  DoxAI''s developer surface includes support, documentation, engineering blog, and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 16.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.12
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DoxAI Domain Security
  slug: doxai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: doxai
tags:
- Artificial Intelligence
- Workflow Automation
- Document Processing
- Compliance
- Enterprise
website: https://doxai.co
---
