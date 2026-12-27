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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Hebrew Bible App providing biblical texts and resources.
  name: Hebrew Bible App API
  slug: hebrew-bible-app-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/hebrewbible-app/conformance/hebrewbible-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hebrewbible-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hebrewbible-app/llms/hebrewbible-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hebrewbible-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/hebrewbible-app/mcp/hebrewbible-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hebrewbible-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hebrewbible-app/well-known/hebrewbible-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hebrewbible-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/hebrewbible-app/hosts/hebrewbible-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hebrewbible-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/hebrewbible-app/vendors/hebrewbible-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hebrewbible-app-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hebrewbible.app/en/about/documents/privacy_policy
- group: commercial
  title: ''
  type: Pricing
  url: https://hebrewbible.app/en/plans
- group: docs
  title: ''
  type: APIReference
  url: https://hebrewbible.app/en/resources/reference/Genesis.1
- group: auth
  href: https://artifacts.apis.io/hebrewbible-app/security/hebrewbible-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hebrewbible-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hebrewbible.app/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hebrewbible.app/.well-known/agent-skills/index.json
created: '2026-11-11'
description: Hebrew Bible App provides a free online Jewish Bible platform offering the complete Torah, Tanakh, and Hebrew scriptures with word‑by‑word interlinear audio in multiple languages, commentary from classical scholars such as Rashi, Rambam, and Ibn Ezra, and features like weekly Parsha, study tools, community chat, and premium plans. The service is built by Cohen Apps in Jerusalem and aims to make Jewish texts accessible worldwide.
image: https://hebrewbible.app/assets/images/bg-welcome.webp
layout: provider
mcp_servers:
- description: Remote MCP server at hebrewbible.app.
  name: Hebrew Bible App MCP Server
  slug: hebrewbible-app-mcp-yml
modified: '2026-11-11'
name: Hebrew Bible App
nav: Providers
network: true
overview: 'Hebrew Bible App is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bible, Judaism, Education, Open Source, and Community.


  Hebrew Bible App''s developer surface includes pricing, API reference, and 10 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 18.4
      score: 8.0
      weight: 0.15
    base: 11.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hebrew Bible App Domain Security
  slug: hebrewbible-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hebrewbible-app
tags:
- Bible
- Judaism
- Education
- Open Source
- Community
website: https://hebrewbible.app/
---
