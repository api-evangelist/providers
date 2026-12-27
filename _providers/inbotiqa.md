---
access_model:
  confidence: low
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
- group: commercial
  href: https://artifacts.apis.io/inbotiqa/plans/inbotiqa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inbotiqa-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/inbotiqa/security/inbotiqa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inbotiqa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inbotiqa.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://inbotiqa.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://inbotiqa.com/blog/
- group: start
  title: ''
  type: Login
  url: https://inbotiqa.com/login
- group: operate
  title: ''
  type: Support
  url: https://inbotiqa.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/78152246
- group: other
  href: https://artifacts.apis.io/inbotiqa/privacy/inbotiqa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inbotiqa-privacy-policy.yml
created: '2026-07-17'
description: INBOTIQA is a UK-based fintech whose flagship product, YUDOmail, is an Intelligent Business Email and shared-mailbox management platform for high-volume group inboxes at banks, BPOs and financial-services operations teams. YUDOmail layers over Microsoft 365 and Google Workspace to turn incoming emails into assigned, trackable tasks with ownership, due dates, SLA tracking, machine-learning triage and sentiment analysis, audit trails and analytics, without replacing the underlying email platform. It deploys in the cloud or on-premises, integrates with Symphony chat and Microsoft Teams, and is used across KYC, FX, collateral, settlements and trade-support functions. INBOTIQA was a 2019 Barclays Accelerator (powered by Techstars) company.
image: https://inbotiqa.com/wp-content/uploads/2024/11/ban-dev-1.png
layout: provider
modified: '2026-07-19'
name: INBOTIQA
nav: Providers
network: true
overview: 'INBOTIQA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Shared Inbox, Workflows, and Fintech.


  INBOTIQA''s developer surface includes pricing, engineering blog, support, and 6 more developer resources.'
plans:
- name: INBOTIQA Plans Pricing
  plan_count: 4
  slug: inbotiqa-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 17.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.26
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inbotiqa/inbotiqa-2026-07-25T222222.png
security:
- kind: domain-security
  name: INBOTIQA Domain Security
  slug: inbotiqa-domain-security
  summary_line: TLSv1.3 · DMARC
slug: inbotiqa
tags:
- Company
- Email
- Shared Inbox
- Workflows
- Fintech
- Financial Services
- Machine Learning
- Productivity
- Collaboration
- Software-as-a-Service
website: https://inbotiqa.com/
---
