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
  href: https://artifacts.apis.io/redef/security/redef-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redef-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redef.com/
- group: operate
  title: ''
  type: Support
  url: https://redef.com/info/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redef.com/info/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redef.com/info/terms
- group: start
  title: ''
  type: SignUp
  url: https://redef.com/signup/join
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/REDEF
- group: agent
  href: https://artifacts.apis.io/redef/llms/redef-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redef-llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://redef.com/info/about
- group: commercial
  href: https://artifacts.apis.io/redef/terms/redef-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/redef-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/redef/privacy/redef-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/redef-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/redef/eligibility/redef-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/redef-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/redef/data-license/redef-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/redef-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: REDEF is a hand-curated consumer media site and email newsletter with no developer program at all — redef.com answers every probed API path (/openapi.json, /graphql, /api, /docs, /llms.txt and all /.well-known/*) with the identical 504,882-byte HTML catch-all page it serves for "/", api./developer./docs.redef.com are NXDOMAIN, and the REDEF GitHub org holds one forked EJS build tool from 2015.
  evidence:
  - status: 200
    url: https://redef.com/openapi.json
  - status: 200
    url: https://redef.com/.well-known/agent-card.json
  - status: 200
    url: https://redef.com/api
  - status: 200
    url: https://redef.com/open_search.xml
  - status: 200
    url: https://api.github.com/orgs/REDEF/repos
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: REDEF is a media curation and newsletter company founded and led by Jason Hirschhorn (CEO + Chief Curator) that "DJs the internet" — surfacing daily remixes of the stories, people, and ideas that matter across Media, Fashion, Music, Sports, and Tech. Readers follow curated Mixes, Sets, Originals, Charts, and email Newsletters ("interest remixes for curious minds"), and can build and share their own mixes. ReDEF was surfaced as a portfolio company of bloomberg-beta and added to the API Evangelist network; enrichment found a public consumer content website (redef.com) but no public developer program, API, documentation, or machine-readable surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/redef.png
layout: provider
modified: '2026-08-13'
name: ReDEF
nav: Providers
network: true
overview: 'ReDEF is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Curation, Newsletters, and Content.


  ReDEF''s developer surface includes support, signup flow, documentation, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/redef/redef-2026-09-02T153144.png
security:
- kind: domain-security
  name: ReDEF Domain Security
  slug: redef-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: redef
tags:
- Company
- Media
- Curation
- Newsletters
- Content
- Publishing
- Pop Culture
- Podcasts
website: https://redef.com/
---
