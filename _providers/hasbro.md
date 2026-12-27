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
- group: other
  href: https://artifacts.apis.io/hasbro/hosts/hasbro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hasbro-hosts.yml
- group: other
  href: https://artifacts.apis.io/hasbro/vendors/hasbro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hasbro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.hasbro.com/en-us/legal/terms
- group: commercial
  href: https://docs.hasbro.com/en-us/legal/privacy
  title: ''
  type: PrivacyPolicy
  url: https://docs.hasbro.com/en-us/legal/privacy?utm_source=consumercare_footer&utm_medium=referral&utm_campaign=internal_referral
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hasbro.com/
- group: auth
  href: https://artifacts.apis.io/hasbro/security/hasbro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hasbro-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hasbro
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hasbro
- group: company
  title: ''
  type: Website
  url: https://www.hasbro.com
- group: other
  title: ''
  type: Corporate
  url: https://corporate.hasbro.com
- group: company
  title: ''
  type: Investor Relations
  url: https://investor.hasbro.com
- group: company
  title: ''
  type: News
  url: https://newsroom.hasbro.com
- group: company
  title: ''
  type: Careers
  url: https://careers.hasbro.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.hasbro.com
  reason: no-developer-program
  state: none
created: '2026-03-24'
description: 'Hasbro is a global play and entertainment company committed to making the world a better place for children and their families through brands and franchises including NERF, MAGIC: THE GATHERING, MY LITTLE PONY, and TRANSFORMERS. This repository tracks public APIs, developer resources, and machine-readable API artifacts associated with Hasbro. No public developer APIs have been published at this time.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hasbro.png
layout: provider
modified: '2026-04-28'
name: Hasbro
nav: Providers
network: true
overview: 'Hasbro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Toys, Games, Entertainment, and Consumer Products.


  Hasbro''s developer surface includes documentation, product news, and 11 more developer resources.'
press:
- date: ''
  title: 'Hasbro CEO: ''We''re beyond experimentation'' with AI'
  url: https://www.retaildive.com/news/hasbro-ceo-ai-toys/812500/
- date: ''
  title: Hasbro Unveils New Strategy – Playing to Win
  url: https://investor.hasbro.com/news-releases/news-release-details/hasbro-unveils-new-strategy-playing-win
- date: ''
  title: Hasbro CFO talks AI, creativity, and Play-Doh Barbie
  url: https://www.cfodive.com/news/hasbro-cfo-talks-ai-creativity-playdoh-barbie/806478/
- date: ''
  title: Hasbro admits that they're planning to bring AI systems into ...
  url: https://www.reddit.com/r/dndnext/comments/15em0kp/hasbro_admits_that_theyre_planning_to_bring_ai/
- date: ''
  title: Hasbro CEO Says AI Integration Has Been "A Clear Success"
  url: https://www.enworld.org/threads/hasbro-ceo-says-ai-integration-has-been-a-clear-success.717852/
random_paper: 39
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.06
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.4
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 3.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hasbro/hasbro-2026-06-20T182528.png
security:
- kind: domain-security
  name: Hasbro Domain Security
  slug: hasbro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hasbro
tags:
- Fortune 500
- Toys
- Games
- Entertainment
- Consumer Products
- Brands
website: https://www.hasbro.com
---
