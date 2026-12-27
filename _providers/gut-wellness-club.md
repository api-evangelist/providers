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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/gut-wellness-club/security/gut-wellness-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gut-wellness-club-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gut-wellness-club/mcp/gut-wellness-club-mcp.yml
  title: Wix Site MCP (Site Visitor Assistant)
  type: MCPServer
  url: mcp/gut-wellness-club-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gut-wellness-club/llms/gut-wellness-club-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gut-wellness-club-llms.txt
- group: agent
  href: https://artifacts.apis.io/gut-wellness-club/well-known/gut-wellness-club-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gut-wellness-club-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gutwellnessclub.in/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.gutwellnessclub.in/contact-1
- group: company
  title: ''
  type: Website
  url: https://www.gutwellnessclub.in/
- group: commercial
  href: https://artifacts.apis.io/gut-wellness-club/terms/gut-wellness-club-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gut-wellness-club-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gut-wellness-club/eligibility/gut-wellness-club-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gut-wellness-club-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gut-wellness-club/data-license/gut-wellness-club-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gut-wellness-club-data-license.yml
created: '2026-07-17'
description: 'Gut Wellness Club is an India-based consumer wellness brand offering a "Gut Reset" program that promises to resolve digestive issues in 15-20 days using natural traditional foods, yoga, Ayurveda, and Naturopathy as an alternative to medication. The site is Wix-hosted and, notably for a consumer brand, exposes agent-native surfaces: a published /llms.txt and a live, hosted Wix Site MCP endpoint that lets AI agents retrieve business details, search the site, and access Wix REST APIs without scraping. It has no first-party developer API, OpenAPI, or SDKs. Surfaced via Accel portfolio mining and enriched from its real public agent surfaces.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gut-wellness-club.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.gutwellnessclub.in over HTTP; 10 tools listed.
  name: Wix Site MCP (Site Visitor Assistant)
  slug: site-visitor-assistant-for-site-gut-wellness-club
modified: '2026-07-19'
name: Gut Wellness Club
nav: Providers
network: true
overview: 'Gut Wellness Club is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Wellness, Health, and Consumer.


  Gut Wellness Club''s developer surface includes support and 9 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 10.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.03
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.0
  provenance:
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/gut-wellness-club/gut-wellness-club-2026-07-25T220445.png
security:
- kind: domain-security
  name: Gut Wellness Club Domain Security
  slug: gut-wellness-club-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gut-wellness-club
tags:
- Company
- Artificial Intelligence
- Wellness
- Health
- Consumer
- Gut Health
- Ayurveda
- MCP
- Agent-Native
website: https://www.gutwellnessclub.in/
---
