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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AlgoSurg licenses its segmentation, landmark and surgical-planning models to medical device companies as "an AI / algorithm API inside your software" (one of three delivery options alongside white-lab
  name: AlgoSurg AI / Algorithm API
  slug: algosurg-ai-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/algosurg-inc/lifecycle/algosurg-inc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/algosurg-inc-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/algosurg-inc/llms/algosurg-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/algosurg-inc-llms.txt
- group: other
  href: https://artifacts.apis.io/algosurg-inc/hosts/algosurg-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/algosurg-inc-hosts.yml
- group: build
  href: https://artifacts.apis.io/algosurg-inc/integrations/algosurg-inc-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/algosurg-inc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/algosurg-inc/vendors/algosurg-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/algosurg-inc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/algosurg-inc/security/algosurg-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algosurg-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.algosurg.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.algosurg.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.algosurg.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/algosurg
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@algosurg
created: '2026-12-09'
description: AlgoSurg Inc builds surgical AI for medical device companies, turning patient CT and MRI scans into surgeon-approved, robot-ready procedure plans. Its Anatomy AI segments bone, tumor and landmarks, its planning software proposes implants and resections for surgeon approval, and an intra-operative registration module is in prototype. The software is licensed non-exclusively to device makers, delivered as an AI/algorithm API, white-labeled software or integrated into robots, navigation systems and patient-specific devices; its knee planning AI ships on partner Meril's MISSO robot. AlgoSurg Inc is a U.S. (Delaware) parent with an operating subsidiary in Mumbai, founded in 2018 and backed by Y Combinator (W18).
image: https://www.algosurg.ai/assets/share-home-v2.jpg
layout: provider
modified: '2026-12-09'
name: AlgoSurg
nav: Providers
network: true
overview: 'AlgoSurg is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Surgical AI, and Medical Imaging.


  AlgoSurg''s developer surface includes YouTube channel and 10 more developer resources.'
plans:
- name: AlgoSurg Plans Pricing
  plan_count: 0
  slug: algosurg-inc-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: AlgoSurg Rate Limits
  slug: algosurg-inc-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 12.1
      score: 6.7
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.88
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AlgoSurg Domain Security
  slug: algosurg-inc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: algosurg-inc
tags:
- Company
- Healthcare
- Medical Devices
- Surgical AI
- Medical Imaging
- Surgical Robotics
- Artificial Intelligence
website: https://www.algosurg.ai/
---
