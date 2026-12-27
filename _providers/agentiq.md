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
  url: https://agentiq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.lynq.network/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.agentiq.com/
- group: company
  title: ''
  type: Blog
  url: https://agentiq.com/the-scoop/
- group: start
  title: ''
  type: SignUp
  url: https://agentiq.com/demo
- group: operate
  title: ''
  type: Support
  url: mailto:hello@agentiq.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentiq.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agentiq
- group: auth
  title: ''
  type: Compliance
  url: https://agentiq.com/security-and-accessibility
- group: design
  href: https://artifacts.apis.io/agentiq/conformance/agentiq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentiq-conformance.yml
- group: auth
  href: https://artifacts.apis.io/agentiq/security/agentiq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/agentiq-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/agentiq/security/agentiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentiq-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/agentiq/llms/agentiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentiq-llms.txt
- group: other
  href: https://artifacts.apis.io/agentiq/privacy/agentiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentiq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentiq/compliance/agentiq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/agentiq-compliance.yml
created: '2026-07-17'
description: Agent IQ is an AI-powered relationship-banking and institutional-intelligence platform for banks and credit unions. Its Lynq platform connects account holders with a personal banker across persistent digital channels — messaging, SMS, voice, social (WhatsApp/Facebook), web chat, co-browsing and video banking — while its agentic-AI products (Smart Assist, Smart Drive, Smart Control) guide staff and automate back-office workflows. Delivered as SaaS with single-tenant deployment per institution and integrations into digital-banking cores (Q2, Narmi, Jack Henry Banno, ebankIT, FIS, Fiserv, Lumin, Apiture) via APIs and webhooks. SOC 2 Type II and WCAG 2.1 AA. Headquartered in Austin, Texas and backed by Sierra Ventures.
image: https://agentiq.com/hubfs/hero_video_thumbnail.png
layout: provider
modified: '2026-07-17'
name: AgentIQ
nav: Providers
network: true
overview: 'AgentIQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Banking, Financial Services, and Conversational AI.


  AgentIQ''s developer surface includes documentation, engineering blog, signup flow, support, and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 20.4
      score: 12.5
      weight: 0.15
    base: 21.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentiq/agentiq-2026-07-25T195233.png
security:
- kind: domain-security
  name: AgentIQ Domain Security
  slug: agentiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AgentIQ Trust Center
  slug: agentiq-trust-center
  summary_line: SOC 2
slug: agentiq
tags:
- Company
- Artificial Intelligence
- Banking
- Financial Services
- Conversational AI
- Customer Engagement
- Relationship Banking
- AI Agents
website: https://agentiq.com/
---
