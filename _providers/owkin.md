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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
  score: 22.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.owkin.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.owkin.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.owkin.com/getting-started/quickstart-guide
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/owkin
- group: company
  title: ''
  type: Blog
  url: https://www.owkin.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.owkin.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.owkin.com/getting-started/service-tiers
- group: start
  title: ''
  type: SignUp
  url: https://k.owkin.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.owkin.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.owkin.com/terms-of-use
- group: agent
  href: https://artifacts.apis.io/owkin/llms/owkin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/owkin-llms.txt
- group: auth
  href: https://artifacts.apis.io/owkin/security/owkin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/owkin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/owkin/terms/owkin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/owkin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/owkin/privacy/owkin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/owkin-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/owkin/ai-preferences/owkin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/owkin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/owkin/data-license/owkin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/owkin-data-license.yml
created: '2026-07-17'
description: Owkin is a French-American AI-biotech company (offices in New York, Paris, and London) that builds K Pro, an agentic "AI biology" platform for pharmaceutical and biotech R&D. K Pro pairs large-language-model agents with Owkin's multimodal patient-data network — spanning 164 academic institutions, the MOSAIC spatial-omics dataset, and public sources such as TCGA and PubMed — to help scientists identify drug targets, prioritize indications, explore cohorts, review literature, and navigate clinical trials. Owkin is also known for open-source federated-learning and computational- pathology research (FLamby, PyDESeq2, HistoSSLscaling). The company is backed by GV (Google Ventures). Owkin exposes product documentation and an agentic app (K Pro) but no public developer/REST API.
image: https://cdn.prod.website-files.com/6391f9bc53c032303ab23fb0/6846da3abb1bef83bcbc29c3_Open-Graph-Owkin-Home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.k.owkin.com over HTTP.
  name: OWKIN MCP Server
  slug: owkin
modified: '2026-07-20'
name: OWKIN
nav: Providers
network: true
overview: 'OWKIN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Biotechnology, Drug Discovery, and Healthcare.


  OWKIN''s developer surface includes documentation, getting-started guide, engineering blog, support, pricing, signup flow, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 12.1
      score: 9.0
      weight: 0.15
    base: 19.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.23
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 19.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/owkin/owkin-2026-08-07T191147.png
security:
- kind: domain-security
  name: OWKIN Domain Security
  slug: owkin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: owkin
tags:
- Company
- Artificial Intelligence
- Biotechnology
- Drug Discovery
- Healthcare
- Machine Learning
- Precision Medicine
- Life Sciences
- Federated Learning
- AI Agents
website: https://www.owkin.com
---
