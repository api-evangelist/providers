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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/akasa/security/akasa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akasa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://akasa.com
- group: company
  title: ''
  type: Blog
  url: https://akasa.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://akasa.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://akasa.com/contact-us
- group: other
  href: https://artifacts.apis.io/akasa/privacy/akasa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/akasa-privacy-policy.yml
created: '2026-07-17'
description: AKASA is a generative AI company for healthcare revenue cycle management (RCM), building AI-powered products that automate coding, clinical documentation integrity (CDI), prior authorization status, and claim status work for hospitals and health systems. Its platform includes the Prebill Optimization Suite (Coding Optimizer and CDI Optimizer), AI Advisor, Auth Status, and Claim Status, trained on millions of clinical and financial documents. AKASA reports serving 650+ hospitals and 6,500+ outpatient facilities across all 50 states, with customers citing reductions in A/R days and hundreds of monthly staff hours saved. The company was surfaced as an a16z portfolio company and added to the API Evangelist network for enrichment; it publishes no public developer API or documentation at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/akasa.png
layout: provider
modified: '2026-07-17'
name: AKASA
nav: Providers
network: true
overview: 'AKASA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Generative AI, and Revenue Cycle Management.


  AKASA''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.78
  coverage:
    artifact_dirs: 7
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/akasa/akasa-2026-07-25T195507.png
security:
- kind: domain-security
  name: AKASA Domain Security
  slug: akasa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: akasa
tags:
- Company
- Healthcare
- Artificial Intelligence
- Generative AI
- Revenue Cycle Management
- Medical Coding
- Health Systems
- Automation
website: https://akasa.com
---
