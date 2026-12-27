---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote, anonymous Model Context Protocol server for Learn on Wonder: search, browse and read the masterclasses, sessions and weekly live critiques (Jams) published on the Wonder filmmaking community p'
  name: Wonder Learn MCP Server
  slug: wonder-learn-mcp
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/wonder-studios/conventions/wonder-studios-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wonder-studios-conventions.yml
- group: agent
  href: https://artifacts.apis.io/wonder-studios/llms/wonder-studios-platform-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wonder-studios-platform-llms.txt
- group: agent
  href: https://artifacts.apis.io/wonder-studios/llms/wonder-studios-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wonder-studios-llms.txt
- group: other
  href: https://artifacts.apis.io/wonder-studios/hosts/wonder-studios-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wonder-studios-hosts.yml
- group: other
  href: https://artifacts.apis.io/wonder-studios/vendors/wonder-studios-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wonder-studios-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://wonderstudios.com/
- group: auth
  href: https://artifacts.apis.io/wonder-studios/security/wonder-studios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wonder-studios-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://wonderstudios.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wonderstudios.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wonderstudios.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://joinwonder.film/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wearewonderstudios
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@WonderStudiosOfficial
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://joinwonder.film/contact
- group: other
  title: ''
  type: NoticeAndAction
  url: https://joinwonder.film/contact
created: '2026-12-24'
description: Wonder Studios (trading name of Rabbit Hole Labs Ltd, London) is a creative agency and independent AI film studio pairing AI with classic filmmaking to make campaigns, branded content, music videos, films and series for global brands and artists. It also runs Wonder (joinwonder.film), an invite-only community platform where AI filmmakers learn, share work and find jobs. Wonder publishes no public REST API; its Learn catalog of masterclasses, sessions and Jams is served over a free, anonymous remote MCP server. Backed by Atomico.
image: https://wonderstudios.com/opengraph-image
layout: provider
mcp_servers:
- description: Official remote MCP server for Learn on Wonder (joinwonder.film), the filmmaking community platform run by Wonder Studios (Rabbit Hole Labs Ltd). Advertised in the provider llms.txt ("Learn alone is a
  name: Wonder MCP server
  slug: wonder-community
modified: '2026-12-24'
name: Wonder Studios
nav: Providers
network: true
overview: 'Wonder Studios is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Film Studio, Creative Agency, Filmmaking, and Generative Video.


  Wonder Studios'' developer surface includes engineering blog, support, YouTube channel, and 12 more developer resources.'
random_paper: 39
rate_limits:
- limit_count: 0
  name: Wonder Studios Rate Limits
  slug: wonder-studios-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 18.4
      score: 17.0
      weight: 0.15
    base: 14.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.95
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wonder Studios Domain Security
  slug: wonder-studios-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wonder-studios
tags:
- Company
- AI Film Studio
- Creative Agency
- Filmmaking
- Generative Video
- Community
- MCP
- Education
website: https://wonderstudios.com/
---
