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
    agentic_commerce: platform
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
    mcp_server: platform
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
  score: 3.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.intuitionrobotics.com
- group: company
  title: ''
  type: Blog
  url: https://www.intuitionrobotics.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intuitionrobotics.com/information/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intuitionrobotics.com/information/privacy-policy
- group: agent
  href: https://artifacts.apis.io/intuition-robotics/llms/intuition-robotics-llms.txt
  title: ElliQ agent instructions (llms.txt)
  type: LLMsTxt
  url: llms/intuition-robotics-llms.txt
- group: agent
  href: https://artifacts.apis.io/intuition-robotics/well-known/intuition-robotics-well-known.yml
  title: Well-known discovery index (UCP)
  type: WellKnown
  url: well-known/intuition-robotics-well-known.yml
- group: agent
  href: https://artifacts.apis.io/intuition-robotics/mcp/intuition-robotics-mcp.yml
  title: ElliQ UCP shopping MCP
  type: MCPServer
  url: mcp/intuition-robotics-mcp.yml
- group: auth
  href: https://artifacts.apis.io/intuition-robotics/security/intuition-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intuition-robotics-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/intuition-robotics/terms/intuition-robotics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/intuition-robotics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/intuition-robotics/privacy/intuition-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intuition-robotics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/intuition-robotics/eligibility/intuition-robotics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/intuition-robotics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/intuition-robotics/ai-preferences/intuition-robotics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/intuition-robotics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/intuition-robotics/data-license/intuition-robotics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/intuition-robotics-data-license.yml
created: '2026-07-17'
description: Intuition Robotics is a Tel Aviv-based AI company (with offices in the United States, Japan, and Greece) building social companion technology for older adults. Its flagship product, ElliQ, is an AI care companion robot that proactively engages users through natural conversation, body language, lights, and sound, powered by a proprietary "Relationship Orchestrator" cognitive-AI platform and multiple large language models to support health, wellness, cognitive engagement, and reducing loneliness. Intuition Robotics publishes no first-party developer API, SDK, or developer portal; the ElliQ product store (elliq.com, on Shopify) does expose an agent-commerce surface via the Universal Commerce Protocol (UCP), including a published llms.txt and a UCP shopping MCP endpoint for agent-driven catalog search and checkout. Backed by Bloomberg Beta among other investors.
image: https://cdn.prod.website-files.com/6624a84c242b2715e03c637f/664831e6488ee99b3daa93fa_f.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at elliq.com; 8 tools listed.
  name: ElliQ UCP shopping MCP
  slug: elliq-ucp-shopping
modified: '2026-07-19'
name: Intuition Robotics
nav: Providers
network: true
overview: 'Intuition Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Artificial Intelligence, Elder Care, and Consumer Electronics.


  Intuition Robotics'' developer surface includes engineering blog and 12 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 12.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.95
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 12.0
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intuition-robotics/intuition-robotics-2026-07-25T222727.png
security:
- kind: domain-security
  name: Intuition Robotics Domain Security
  slug: intuition-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intuition-robotics
tags:
- Company
- Robotics
- Artificial Intelligence
- Elder Care
- Consumer Electronics
- Healthcare
- Agentic Commerce
website: https://www.intuitionrobotics.com
---
