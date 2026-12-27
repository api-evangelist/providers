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
- group: company
  title: ''
  type: Blog
  url: https://divestudios.io/blog/
- group: auth
  href: https://artifacts.apis.io/dive-studios/security/dive-studios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dive-studios-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dive-studios/llms/dive-studios-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dive-studios-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://divestudios.io/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://divestudios.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://divestudios.io/contact
- group: company
  title: ''
  type: Website
  url: https://divestudios.io
- group: commercial
  href: https://artifacts.apis.io/dive-studios/terms/dive-studios-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dive-studios-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dive-studios/privacy/dive-studios-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dive-studios-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dive-studios/eligibility/dive-studios-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dive-studios-eligibility.yml
coverage:
  checked: '2026-08-12'
  detail: DIVE Studios sells K-entertainment media, advertising and creator campaigns — its sitemap is 40 marketing and case-study pages with no developer, docs or reference route, the word "API" appears nowhere on the site, and no api./developer./docs. subdomain resolves; the only machine-readable thing it publishes is an llms.txt describing those same marketing pages.
  evidence:
  - status: 200
    url: https://divestudios.io/sitemap.xml
  - status: 404
    url: https://divestudios.io/openapi.json
  - status: 404
    url: https://divestudios.io/.well-known/agent-card.json
  - status: 200
    url: https://divestudios.io/llms.txt
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'DIVE Studios is a global K-entertainment media platform that produces original shows, podcasts, and short-form social content, reaching over 135M Gen Z and Millennial fans and 5B+ lifetime views. The company operates two commercial arms: DIVE Media, which sells advertising and branded content across its podcast, video, and social network, and DIVE Agency (DIVE X), which builds creator, influencer, and celebrity marketing campaigns for global brands connecting with K-culture audiences. It publishes an llms.txt describing its pages but exposes no public developer API, SDK, or portal. Surfaced as a 500 Global portfolio company and profiled in the API Evangelist network.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dive-studios.png
layout: provider
modified: '2026-10-06'
name: DIVE studios
nav: Providers
network: true
overview: 'DIVE studios is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, K-Entertainment, Advertising, and Influencer Marketing.


  DIVE studios'' developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.19
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dive-studios/dive-studios-2026-07-25T212125.png
security:
- kind: domain-security
  name: DIVE studios Domain Security
  slug: dive-studios-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dive-studios
tags:
- Company
- Media
- K-Entertainment
- Advertising
- Influencer Marketing
- Content
- Entertainment
website: https://divestudios.io
---
