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
- group: company
  title: ''
  type: Website
  url: https://penfield.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.penfield.ai/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.penfield.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://academy.penfield.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://penfield.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://penfield.ai/book-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://penfield.ai/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://docs.penfield.ai/trustcenter/
- group: auth
  title: ''
  type: Compliance
  url: https://docs.penfield.ai/trustcenter/
- group: design
  href: https://artifacts.apis.io/penfieldai/conformance/penfieldai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/penfieldai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/penfieldai/security/penfieldai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/penfieldai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/penfieldai/llms/penfieldai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/penfieldai-llms.txt
- group: other
  href: https://artifacts.apis.io/penfieldai/privacy/penfieldai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/penfieldai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/penfieldai/compliance/penfieldai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/penfieldai-compliance.yml
created: '2026-07-17'
description: Penfield.AI is a human-machine intelligence and process-verification platform for security operations. It enforces standard operating procedures across Security Operations Centers (SOC), IAM, MSSP, and GRC teams, provides real-time analyst productivity and shift-level queue visibility, and governs AI agents so they follow approved procedures rather than acting unsupervised. The platform is self-hosted (Kubernetes, Azure, or on-prem) and integrates with tools such as Microsoft Sentinel. Backed by 500 Global. This API Evangelist profile was enriched from Penfield.AI's public web presence; the company publishes no public REST/GraphQL API, OpenAPI spec, or SDK because the product deploys into the customer's own infrastructure.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/penfieldai.png
layout: provider
modified: '2026-07-20'
name: Penfield.AI
nav: Providers
network: true
overview: 'Penfield.AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Security Operations, SOC, and AI Governance.


  Penfield.AI''s developer surface includes documentation, getting-started guide, pricing, signup flow, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 23.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 23.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/penfieldai/penfieldai-2026-09-02T150957.png
security:
- kind: domain-security
  name: Penfield.AI Domain Security
  slug: penfieldai-domain-security
  summary_line: TLSv1.3
- kind: trust-center
  name: Penfield.AI Trust Center
  slug: penfieldai-trust-center
  summary_line: SOC 2 Type II, ISO 27001
slug: penfieldai
tags:
- Company
- Cybersecurity
- Security Operations
- SOC
- AI Governance
- Compliance
- Process Verification
- MSSP
website: https://penfield.ai
---
