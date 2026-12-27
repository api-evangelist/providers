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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/convoke/security/convoke-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convoke-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.convoke.bio/
- group: company
  title: ''
  type: About
  url: https://www.convoke.bio/about
- group: other
  title: ''
  type: Platform
  url: https://www.convoke.bio/platform
- group: company
  title: ''
  type: Blog
  url: https://www.convoke.bio/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.convoke.bio/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/convokebio
- group: company
  title: ''
  type: Twitter
  url: https://x.com/convokebio
- group: other
  href: https://artifacts.apis.io/convoke/privacy/convoke-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/convoke-privacy-policy.yml
created: '2026-07-17'
description: Convoke is building an AI-native operating system for the biopharmaceutical industry. Founded in 2024 and based in South San Francisco, the platform unifies fragmented internal knowledge, workflows, and external data into a continuously updating workspace, codifies the decision logic behind high-stakes choices, and generates critical deliverables such as competitive intelligence briefs, portfolio strategy analyses, market research, and scientific manuscripts across the drug development lifecycle. Convoke serves biopharma teams working in business development, competitive intelligence, portfolio strategy, market research, and medical affairs. The company raised an $8.6M seed round co-led by Kleiner Perkins and Dimension. As of this profile, Convoke publishes a public marketing and company site but no public developer API, SDK, or documentation surface.
image: https://framerusercontent.com/images/Iv0xFY0plj2ZF7UOeWLJ7vJcdy8.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.convoke.bio over HTTP.
  name: Convoke MCP Server
  slug: convoke
modified: '2026-07-18'
name: Convoke
nav: Providers
network: true
overview: 'Convoke is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Biopharma, Pharmaceuticals, and Life Sciences.


  Convoke''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 8.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.05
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
    developer_ergonomics: 2.3
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 7.1
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/convoke/convoke-2026-07-25T210354.png
security:
- kind: domain-security
  name: Convoke Domain Security
  slug: convoke-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: convoke
tags:
- Company
- Artificial Intelligence
- Biopharma
- Pharmaceuticals
- Life Sciences
- Drug Development
- Knowledge Work
- Competitive Intelligence
website: https://www.convoke.bio/
---
