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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://corporate.mattel.com/news
- group: auth
  href: https://artifacts.apis.io/mattel/security/mattel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mattel-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mattel
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mattel
- group: company
  title: ''
  type: Website
  url: https://www.mattel.com
description: We empower the next generation to explore the wonder of childhood and reach their full potential. Check out our top toys from Barbie, Hot Wheels, Fisher Price and more on Mattel.com!
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mattel.png
layout: provider
modified: '2026-10-06'
name: Mattel
nav: Providers
network: true
overview: 'Mattel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500.


  Mattel''s developer surface includes engineering blog and 4 more developer resources.'
press:
- date: ''
  title: Mattel and OpenAI Announce Strategic Collaboration
  url: https://corporate.mattel.com/news/mattel-and-openai-announce-strategic-collaboration
- date: ''
  title: OpenAI is moving into new markets as it partners with ...
  url: https://www.facebook.com/financialtimes/posts/openai-is-moving-into-new-markets-as-it-partners-with-mattel-to-make-artificial-/1107542441419132/
- date: ''
  title: Financials - Quarterly Results
  url: https://investors.mattel.com/financials/quarterly-results/default.aspx
- date: ''
  title: 'STATEMENT: Mattel, OpenAI delay AI product launch as ...'
  url: https://pirg.org/media-center/statement-mattel-openai-delay-ai-product-launch-as-senators-demand-transparency-from-toy-companies/
- date: ''
  title: OpenAI Partnership Puts Conversational AI in Mattel Toys
  url: https://www.pymnts.com/news/artificial-intelligence/2025/barbie-gets-brain-openai-partnership-puts-conversational-ai-mattel-toys/
random_paper: 7
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 4.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.69
  coverage:
    artifact_dirs: 7
    catalog_earned: 14.0
    catalog_earned_first_party: 0.0
    catalog_gap: 101.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 32.1
    operational_transparency: 4.8
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mattel/mattel-2026-06-20T185040.png
security:
- kind: domain-security
  name: Mattel Domain Security
  slug: mattel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mattel
tags:
- Fortune 500
website: https://www.mattel.com
---
