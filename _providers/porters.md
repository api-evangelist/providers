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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/porters/security/porters-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/porters-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.withporters.com
- group: company
  title: ''
  type: Blog
  url: https://www.withporters.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withporters.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.withporters.com/demo
- group: company
  title: ''
  type: Careers
  url: https://withporters.notion.site/join-porters-careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/withporters/
- group: other
  href: https://artifacts.apis.io/porters/privacy/porters-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/porters-privacy-policy.yml
created: '2026-07-17'
description: Porters is an AI-native outsourcing partner for European banking operations. Its platform uses AI agents with human oversight to automate high-volume back-office banking processes — account seizure processing (private and public account seizures), insolvency case management from intake to resolution, and chargeback dispute data collection, triage, and resolution. Documents are ingested, extracted, and classified; decisions are made with a human in the loop; and banking actions plus audit reports are generated automatically. Porters hosts data in the EU in line with GDPR, maintains 24/7 audit trails, and does not use customer data for model training. It was founded by veterans of McKinsey, Qonto, Upvest, Solaris, and Roland Berger, and is backed by Earlybird and Seedcamp. No public developer API is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/porters.png
layout: provider
modified: '2026-07-20'
name: Porters
nav: Providers
network: true
overview: 'Porters is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Financial Services, Back Office Automation, and AI Agents.


  Porters'' developer surface includes engineering blog, signup flow, and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 20.4
      score: 4.8
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.62
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/porters/porters-2026-09-02T151809.png
security:
- kind: domain-security
  name: Porters Domain Security
  slug: porters-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: porters
tags:
- Company
- Banking
- Financial Services
- Back Office Automation
- AI Agents
- Compliance
- Insolvency
- Chargebacks
- Europe
website: https://www.withporters.com
---
