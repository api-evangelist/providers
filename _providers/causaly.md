---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Computational access to Causaly's biomedical knowledge graph — 500 million relationships across biomedical concepts (targets, diseases, biomarkers, organ systems) with directional cause-and-effect rel
  name: Causaly Bio Graph API
  slug: causaly-bio-graph-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.causaly.com/
- group: company
  title: ''
  type: Blog
  url: https://www.causaly.com/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/causaly
- group: operate
  title: ''
  type: Support
  url: https://www.causaly.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.causaly.com/request-a-demo
- group: start
  title: ''
  type: Login
  url: https://med.causaly.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.causaly.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.causaly.com/legal/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.causaly.com/
- group: auth
  href: https://artifacts.apis.io/causaly/authentication/causaly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/causaly-authentication.yml
- group: auth
  href: https://artifacts.apis.io/causaly/security/causaly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/causaly-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/causaly/llms/causaly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/causaly-llms.txt
- group: other
  href: https://artifacts.apis.io/causaly/privacy/causaly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/causaly-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/causaly/analytics-skill
created: '2026-07-17'
description: Causaly is an agentic AI platform for life sciences R&D, helping pharmaceutical and biotech organizations accelerate drug discovery, target identification, biomarker research, disease pathophysiology analysis, indication expansion, competitive intelligence, and clinical evidence validation. The platform is built on a high-precision biomedical knowledge graph of roughly 500 million facts and 70 million directional relationships across ~5 million biomedical concepts and 150+ ontology categories, paired with a Scientific Information Retrieval System (SIRS) that filters hallucinations. Causaly exposes this graph programmatically through its Bio Graph API (API-token access plus R/Python client libraries), alongside agentic research, Bio Graph, and Pipeline Graph products.
image: https://cdn.prod.website-files.com/66a8e5ccd2c6460e01d4d385/6718e08fb0203d34b9693190_causaly-logo-footer.svg
layout: provider
modified: '2026-07-18'
name: Causaly
nav: Providers
network: true
overview: 'Causaly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Life Sciences, Biomedical, and Drug Discovery.


  Causaly''s developer surface includes engineering blog, support, signup flow, authentication, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 12.1
      score: 15.9
      weight: 0.15
    base: 19.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 20.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/causaly/causaly-2026-07-25T204815.png
security:
- kind: authentication
  name: Causaly Authentication
  slug: causaly-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Causaly Domain Security
  slug: causaly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Causaly Trust Center
  slug: causaly-trust-center
  summary_line: trust center published
slug: causaly
tags:
- Company
- Artificial Intelligence
- Life Sciences
- Biomedical
- Drug Discovery
- Knowledge Graph
- Pharmaceuticals
- Research
- AI Agents
website: https://www.causaly.com/
---
