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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://openmethods.com/trust
- group: other
  href: https://artifacts.apis.io/openmethods/hosts/openmethods-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openmethods-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://www.openmethods.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.openmethods.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openmethods.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/openmethods/security/openmethods-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/openmethods-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/openmethods/security/openmethods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openmethods-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openmethods.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://status.openmethods.com/mcp
  - status: 200
    url: https://openmethods.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: OpenMethods provides AI‑powered workflow automation for contact‑center agents, enabling plain‑language descriptions to be turned into governed workflows and native screens within CRM platforms such as Zendesk and Oracle. Their PopFlow product connects to all systems of record, offering secure, governed, no‑code workflow creation for contact‑center teams.
image: https://www.openmethods.com/popflow/img/og-image.png
layout: provider
modified: '2026-12-17'
name: OpenMethods
nav: Providers
network: true
overview: 'OpenMethods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Workflows, Contact Center, CRM, and Automation.


  OpenMethods'' developer surface includes support and 7 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 15.1
      score: 10.3
      weight: 0.15
    base: 11.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.16
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenMethods Domain Security
  slug: openmethods-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: OpenMethods Trust Center
  slug: openmethods-trust-center
  summary_line: ISO 27001
slug: openmethods
tags:
- Artificial Intelligence
- Workflows
- Contact Center
- CRM
- Automation
- Company
website: https://openmethods.com/
---
