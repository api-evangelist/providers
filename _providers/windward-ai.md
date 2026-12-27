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
  href: https://artifacts.apis.io/windward-ai/security/windward-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/windward-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://windward.ai
- group: other
  title: ''
  type: API
  url: https://windward.ai/api/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.windward.ai
- group: docs
  title: ''
  type: APIReference
  url: https://developer.windward.ai/reference/overview
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.windward.ai/llms.txt
- group: other
  title: ''
  type: Solutions
  url: https://windward.ai/solutions/
- group: auth
  title: ''
  type: RiskAndCompliance
  url: https://windward.ai/solutions/risk-compliance/
- group: other
  title: ''
  type: BusinessIntelligence
  url: https://windward.ai/solutions/business-intelligence/
- group: other
  title: ''
  type: DefenseIntelligence
  url: https://windward.ai/solutions/defense-intelligence/
- group: auth
  title: ''
  type: BorderAndAssetSecurity
  url: https://windward.ai/solutions/border-asset-security/
- group: other
  title: ''
  type: ContainerTracking
  url: https://windward.ai/solutions/container-tracking/
- group: other
  title: ''
  type: KnowledgeBase
  url: https://windward.ai/knowledge-base/
- group: company
  title: ''
  type: Blog
  url: https://windward.ai/blog/
- group: other
  title: ''
  type: Glossary
  url: https://windward.ai/glossary/
- group: other
  title: ''
  type: Company
  url: https://windward.ai/company/
- group: company
  title: ''
  type: Careers
  url: https://windward.ai/careers/
- group: operate
  title: ''
  type: Contact
  url: https://windward.ai/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/windward-ltd-
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/windwardltd
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@windwardltd
created: '2026-05-25'
description: Windward is a Maritime AI company headquartered in London and Washington D.C. delivering mission-grade, multi-source maritime intelligence for defense agencies, law enforcement, customs, energy and commodity traders, marine insurers, shippers, and financial institutions. Founded by CEO Ami Daniel, Windward fuses AIS data, remote sensing (EO, SAR, RF GEOINT), proprietary behavioral analytics, and generative AI into a single Maritime AI platform covering vessel screening, ownership and entity resolution, sanctions exposure, deceptive shipping detection, ship-to-ship transfer analysis, IUU fishing detection, smuggling detection, container tracking, and maritime infrastructure protection. Windward exposes its intelligence through the API Insights Lab, a unified GraphQL API at developer.windward.ai providing programmatic access to vessel risk scores, Organization Defined Risk (ODR), ultimate beneficial ownership, early detection signals, tracked shipments, carriers, and detention
  & demurrage data, along with webhooks and workflow automation. The company has no public REST/OpenAPI surface, no public SDKs, and no public GitHub org — its API is GraphQL-only with managed onboarding and expert-led implementation support.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/windward-ai.png
layout: provider
modified: '2026-05-25'
name: Windward
nav: Providers
network: true
overview: 'Windward is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Maritime, Maritime AI, Maritime Domain Awareness, Vessel Intelligence, and Vessel Risk.


  Windward''s developer surface includes API reference, engineering blog, YouTube channel, and 18 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.79
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.1
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/windward-ai/windward-ai-2026-06-20T201518.png
security:
- kind: domain-security
  name: Windward Domain Security
  slug: windward-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: windward-ai
tags:
- Maritime
- Maritime AI
- Maritime Domain Awareness
- Vessel Intelligence
- Vessel Risk
- Sanctions Screening
- Trade Compliance
- Trade Intelligence
- Risk and Compliance
- Deceptive Shipping
- Ship-to-Ship Transfer
- Container Tracking
- Supply Chain Visibility
- Behavioral Analytics
- Remote Sensing
- AIS
- GEOINT
- IUU Fishing
- Defense and Intelligence
- Border Security
- GraphQL
website: https://windward.ai
---
