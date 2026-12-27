---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/draftpilotai/plans/draftpilotai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/draftpilotai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/draftpilotai/security/draftpilotai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/draftpilotai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/draftpilotai/security/draftpilotai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/draftpilotai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://draftpilot.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://draftpilot.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://draftpilot.ai/request-demo
- group: operate
  title: ''
  type: Support
  url: https://draftpilot.ai/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://draftpilot.frontkb.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://draftpilot.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://draftpilot.ai/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.draftpilot.ai
- group: auth
  title: ''
  type: Compliance
  url: https://trust.draftpilot.ai/
- group: company
  title: ''
  type: Blog
  url: https://draftpilot.substack.com
- group: other
  href: https://artifacts.apis.io/draftpilotai/compliance/draftpilotai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/draftpilotai-compliance.yml
created: '2026-07-17'
description: DraftPilot.ai is an AI-powered contract redlining product for in-house legal teams, delivered as a Microsoft Word add-in. It reviews and marks up contracts against a company's own playbooks in minutes, flagging issues and suggesting edits as tracked changes directly inside Word, with no CLM change required. DraftPilot can generate playbooks from template contracts or prior mark-ups, redraft clauses, and onboard in about three minutes. Founded in 2024 and based in London (Daniel Van Binsbergen, founder of Lexoo), the company is backed by 500 Global and was selected by Axiom to power its Tech+Talent AI contracting initiative. It maintains SOC 2 Type II and ISO 27001 certifications, AES-256 encryption at rest, TLS in transit, GDPR/UK GDPR compliance, and does not use customer data for model training. DraftPilot does not publish a public API, SDKs, or developer documentation; it is a productized legal-AI application.
image: https://www.draftpilot.ai/open-graph/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.draftpilot.ai over HTTP.
  name: DraftPilot.ai MCP Server
  slug: draftpilotai
modified: '2026-07-18'
name: DraftPilot.ai
nav: Providers
network: true
overview: 'DraftPilot.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Contracts, and Contract Review.


  DraftPilot.ai''s developer surface includes pricing, signup flow, support, engineering blog, and 10 more developer resources.'
plans:
- name: DraftPilot.ai Plans Pricing
  plan_count: 2
  slug: draftpilotai-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 22.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.55
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 22.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/draftpilotai/draftpilotai-2026-07-25T212338.png
security:
- kind: domain-security
  name: DraftPilot.ai Domain Security
  slug: draftpilotai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: DraftPilot.ai Trust Center
  slug: draftpilotai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: draftpilotai
tags:
- Company
- Legal
- Legal Tech
- Contracts
- Contract Review
- Contract Redlining
- Artificial Intelligence
- Document Automation
- Microsoft Word
website: https://draftpilot.ai
---
