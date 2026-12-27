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
    mcp_server: documented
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server advertised in the official MCP Registry entry studio.skillfolio/skillfolio ("AI-rebuilt resumes and living portfolio sites with a chatbot employers can question"), wi
  name: Skillfolio MCP Server
  slug: skillfolio-mcp-server
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/skillfolio-studio/changelog/skillfolio-studio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/skillfolio-studio-changelog.yml
- group: other
  href: https://artifacts.apis.io/skillfolio-studio/hosts/skillfolio-studio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skillfolio-studio-hosts.yml
- group: other
  href: https://artifacts.apis.io/skillfolio-studio/vendors/skillfolio-studio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skillfolio-studio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skillfolio-studio/security/skillfolio-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillfolio-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skillfolio.studio/
coverage:
  checked: '2026-11-30'
  detail: Every page on skillfolio.studio and www.skillfolio.studio returns HTTP 402 with x-vercel-error DEPLOYMENT_DISABLED; identity taken from the domain-namespaced official MCP Registry entry studio.skillfolio/skillfolio (title Skillfolio, websiteUrl https://www.skillfolio.studio). No image, docs, legal or support pages could be read.
  evidence:
  - status: 402
    url: https://skillfolio.studio/
  - status: 402
    url: https://www.skillfolio.studio/
  - status: 402
    url: https://www.skillfolio.studio/mcp
  - status: 200
    url: https://registry.modelcontextprotocol.io/v0/servers?search=skillfolio
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Skillfolio (skillfolio.studio) is a service that uses AI to rebuild resumes into living portfolio websites, each with a chatbot that employers can question about the candidate. Its official MCP Registry entry (namespace studio.skillfolio, Streamable HTTP remote at https://www.skillfolio.studio/mcp) describes tools to turn a resume into a portfolio website, look up published profiles, and ask about Skillfolio. As of 2026-11-30 the skillfolio.studio deployment answers HTTP 402 DEPLOYMENT_DISABLED from Vercel, so no site content could be read.
layout: provider
mcp_servers:
- description: ''
  name: Skillfolio MCP Server
  slug: mcp
modified: '2026-11-30'
name: Skillfolio
nav: Providers
network: true
overview: 'Skillfolio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Resume, Portfolio, Careers, and Artificial Intelligence.


  Skillfolio''s developer surface includes changelog and 4 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.37
      facet: regulatory
      mean: 17.9
      score: 2.1
      weight: 0.15
    base: 8.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 65.0
    operational_transparency: 14.3
  previous_composite: 6.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Skillfolio Domain Security
  slug: skillfolio-studio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: skillfolio-studio
tags:
- Company
- Resume
- Portfolio
- Careers
- Artificial Intelligence
- Chatbots
- MCP
website: https://www.skillfolio.studio/
---
