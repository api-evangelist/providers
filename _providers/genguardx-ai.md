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
    auth_clarity: false
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GenGuardX provides a platform for AI governance, risk approvals, and monitoring. Documentation is available at the developer portal.
  name: GenGuardX API
  slug: genguardx-api
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/genguardx-ai/cli/genguardx-ai-cli.yml
  title: ''
  type: CLI
  url: cli/genguardx-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/genguardx-ai/conformance/genguardx-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genguardx-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/genguardx-ai/llms/genguardx-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genguardx-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/genguardx-ai/well-known/genguardx-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genguardx-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/genguardx-ai/hosts/genguardx-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/genguardx-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/genguardx-ai/vendors/genguardx-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/genguardx-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/genguardx-ai/packages/genguardx-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/genguardx-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/genguardx-ai/packages/genguardx-ai-packages.yml
  title: ''
  type: Packages
  url: packages/genguardx-ai-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://genguardx.ai/trust
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genguardx.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://genguardx.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://genguardx.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.genguardx.ai/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.genguardx.ai/
- group: auth
  href: https://artifacts.apis.io/genguardx-ai/security/genguardx-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genguardx-ai-domain-security.yml
- group: company
  href: https://genguardx.ai/
  title: ''
  type: Website
  url: https://genguardx.ai/?utm_source=apis-io&utm_medium=directory&utm_campaign=launch
coverage:
  checked: '2026-12-23'
  detail: Documentation is HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://docs.genguardx.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: GenGuardX is an end‑to‑end AI governance and evaluation platform for regulated enterprises. It enables business teams to test AI agents, risk teams to run standardized evaluations, obtain audit‑ready approvals, and continuously monitor production AI systems. The platform provides a shared record of evidence, risk approvals, and live monitoring to ensure compliance and trustworthy AI deployment.
image: https://genguardx.ai/assets/ggx-splash.jpg
layout: provider
modified: '2026-12-23'
name: GenGuardX
nav: Providers
network: true
overview: 'GenGuardX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Governance, Enterprise, Risk Management, Compliance, and Platform.


  GenGuardX''s developer surface includes CLI, pricing, engineering blog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 22.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.61
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GenGuardX Domain Security
  slug: genguardx-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: genguardx-ai
tags:
- AI Governance
- Enterprise
- Risk Management
- Compliance
- Platform
website: https://genguardx.ai/
---
