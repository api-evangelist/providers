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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://helixar.ai/trust/
- group: agent
  href: https://artifacts.apis.io/helixar-ai/llms/helixar-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helixar-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/helixar-ai/hosts/helixar-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helixar-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/helixar-ai/vendors/helixar-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helixar-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helixar.ai/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://helixar.ai/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Helixar-AI
- group: auth
  href: https://artifacts.apis.io/helixar-ai/security/helixar-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/helixar-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/helixar-ai/security/helixar-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helixar-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helixar.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://helixar.ai/platform/
- group: commercial
  title: ''
  type: Pricing
  url: https://helixar.ai/pricing/
- group: company
  title: ''
  type: About
  url: https://helixar.ai/about/
- group: operate
  title: ''
  type: Contact
  url: https://helixar.ai/contact/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://helixar.ai/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-11'
  detail: The provider’s documentation pages are HTML only and do not expose an OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://helixar.ai/platform/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Helixar provides an AI Governance and Compliance Platform that helps organisations safely adopt artificial intelligence. It offers policy enforcement, cost control, data audit trails, and tools to manage shadow AI across multiple providers. Based in Auckland, Helixar serves enterprises needing regulatory compliance, risk management, and transparent AI usage.
image: https://helixar.ai/social/og-home.png
layout: provider
modified: '2026-11-11'
name: Helixar
nav: Providers
network: true
overview: 'Helixar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Governance, Compliance, Enterprise, and Platform.


  Helixar''s developer surface includes documentation, pricing, and 13 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    base: 15.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helixar-ai/helixar-ai-2026-12-08T214239.png
security:
- kind: domain-security
  name: Helixar Domain Security
  slug: helixar-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Helixar Trust Center
  slug: helixar-ai-trust-center
  summary_line: ISO 27001
slug: helixar-ai
tags:
- Artificial Intelligence
- Governance
- Compliance
- Enterprise
- Platform
website: https://helixar.ai/
---
