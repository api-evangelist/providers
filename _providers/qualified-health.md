---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: other
  href: https://artifacts.apis.io/qualified-health/hosts/qualified-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qualified-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/qualified-health/integrations/qualified-health-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/qualified-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/qualified-health/vendors/qualified-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qualified-health-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.qualifiedhealthai.com/news/the-rise-of-applied-ai-engineering
- group: auth
  href: https://artifacts.apis.io/qualified-health/security/qualified-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qualified-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qualifiedhealthai.com
- group: company
  title: ''
  type: About
  url: https://www.qualifiedhealthai.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.qualifiedhealthai.com/insights
- group: operate
  title: ''
  type: Support
  url: https://www.qualifiedhealthai.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qualifiedhealthai.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qualifiedhealth/
- group: other
  href: https://artifacts.apis.io/qualified-health/privacy/qualified-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qualified-health-privacy-policy.yml
coverage:
  checked: '2026-11-07'
  detail: Qualified Health sells its healthcare generative-AI platform to health systems through enterprise engagements; qualifiedhealthai.com publishes no docs, API reference, pricing or llms.txt, and api.qualifiedhealthai.com answers 404 at its root.
  evidence:
  - status: 200
    url: https://www.qualifiedhealthai.com/our-solutions
  - status: 404
    url: https://api.qualifiedhealthai.com/
  - status: 404
    url: https://www.qualifiedhealthai.com/llms.txt
  - status: 404
    url: https://www.qualifiedhealthai.com/pricing
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Qualified Health is an enterprise, healthcare-native generative AI platform for health systems. It provides a single integration point into clinical, operational, and financial systems, a library of pre-built and validated AI solutions, an agent and workflow builder, unified real-time governance with audit trails and safety checks, and outcomes tracking across clinical, operational, and financial impact. The company is backed by Menlo Ventures and serves health systems including the University of Texas System, Emory Healthcare, Jefferson Health, University of Rochester Medical Center, and Mercy. No public developer API, SDK, or API reference is published; integration is delivered through enterprise engagements.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qualified-health.png
layout: provider
modified: '2026-11-07'
name: Qualified Health
nav: Providers
network: true
overview: 'Qualified Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Generative AI, and Health Systems.


  Qualified Health''s developer surface includes engineering blog, support, and 10 more developer resources.'
plans:
- name: Qualified Health Plans Pricing
  plan_count: 0
  slug: qualified-health-plans-pricing
random_paper: 23
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 8.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.82
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qualified-health/qualified-health-2026-09-02T152600.png
security:
- kind: domain-security
  name: Qualified Health Domain Security
  slug: qualified-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qualified-health
tags:
- Company
- Artificial Intelligence
- Healthcare
- Generative AI
- Health Systems
- AI Governance
- Clinical Workflows
- Enterprise AI
website: https://qualifiedhealthai.com
---
