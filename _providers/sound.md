---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/sound/security/sound-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sound-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sound/security/sound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sound-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sound/well-known/sound-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sound-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sound/well-known/sound-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sound-security.txt
- group: auth
  href: https://artifacts.apis.io/sound/security/sound-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sound-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/sound/packages/sound-packages.yml
  title: ''
  type: Packages
  url: packages/sound-packages.yml
- group: commercial
  href: https://artifacts.apis.io/sound/plans/sound-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sound-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sound/rate-limits/sound-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sound-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/sound/llms/sound-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sound-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.sound.ag/
- group: company
  title: ''
  type: About
  url: https://www.sound.ag/about
- group: other
  title: ''
  type: Products
  url: https://www.sound.ag/sound-solutions
- group: other
  title: ''
  type: Science
  url: https://www.sound.ag/our-science
- group: company
  title: ''
  type: Blog
  url: https://www.sound.ag/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.sound.ag/news
- group: other
  title: ''
  type: Whitepapers
  url: https://www.sound.ag/whitepapers
- group: operate
  title: ''
  type: FAQ
  url: https://www.sound.ag/faq
- group: operate
  title: ''
  type: Support
  url: https://www.sound.ag/contact
- group: company
  title: ''
  type: Careers
  url: https://www.sound.ag/careers
- group: other
  title: ''
  type: Sustainability
  url: https://www.sound.ag/sustainability
- group: start
  title: ''
  type: DealerPortal
  url: https://dealerportal.sound.ag/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/soundag
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sound-agriculture/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sound.ag/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sound.ag/privacy-policy
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/sound_stock/
- group: other
  href: https://artifacts.apis.io/sound/privacy/sound-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sound-privacy-policy.yml
coverage:
  checked: '2026-09-18'
  detail: Sound Agriculture sells physical crop-nutrition biologicals (SOURCE, BLUEPRINT, INFLECT) through dealers and runs a plant-breeding lab; its whole public surface is a Craft CMS marketing site whose API-shaped paths 404, its api./developer./docs. subdomains are a wildcard CNAME to Pardot with no TLS certificate, its only authenticated host is a Salesforce Experience Cloud dealer portal that 302s to /login, and its GitHub org holds lab-automation code and a Postman collection for Leaf Agriculture's API rather than any Sound API.
  evidence:
  - status: 404
    url: https://www.sound.ag/openapi.json
  - status: 404
    url: https://www.sound.ag/api
  - status: 404
    url: https://www.sound.ag/graphql
  - status: 404
    url: https://www.sound.ag/llms.txt
  - status: 404
    url: https://www.sound.ag/.well-known/agent-card.json
  - status: 404
    url: https://www.sound.ag/.well-known/agent.json
  - status: 302
    url: https://dealerportal.sound.ag/api
  - status: 200
    url: https://dealerportal.sound.ag/.well-known/openid-configuration
  - status: 200
    url: https://www.sound.ag/.well-known/security.txt
  - status: 200
    url: https://github.com/soundag
  - status: 200
    url: https://www.sound.ag/
  - status: 403
    url: https://forgeglobal.com/sound_stock/
  reason: not-a-software-company
  state: none
created: '2026-09-18'
description: 'Sound Agriculture is an Emeryville, California agriculture company founded in 2013 by Eric Davidson and Travis Bayer that sells nature-based crop nutrition products to row-crop growers through an independent dealer network: SOURCE, a foliar-applied soil activator that stimulates soil microbes to supply nitrogen and phosphorus; BLUEPRINT, an arbuscular mycorrhizal fungi inoculant; and INFLECT. It also runs an on-demand breeding program that tunes plant gene expression epigenetically without editing DNA. Sound Agriculture is not a software company and publishes no developer program, API, SDK or machine-readable contract; its only authenticated surface is a Salesforce Experience Cloud dealer portal at dealerportal.sound.ag.'
image: https://soundag-usa-production.imgix.net/assets/general/sound-agriculture-seo-image.jpg?w=1200
layout: provider
modified: '2026-09-18'
name: Sound Agriculture
nav: Providers
network: true
overview: 'Sound Agriculture is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Biologicals, and Crop Nutrition.


  Sound Agriculture''s developer surface includes engineering blog, FAQ, support, and 24 more developer resources.'
plans:
- name: Sound Agriculture Plans Pricing
  plan_count: 0
  slug: sound-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Sound Agriculture Rate Limits
  slug: sound-rate-limits
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 12.1
      score: 22.1
      weight: 0.15
    base: 13.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.73
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sound/sound-2026-10-11T130115.png
security:
- kind: domain-security
  name: Sound Agriculture Domain Security
  slug: sound-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sound Agriculture Vulnerability Disclosure
  slug: sound-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: sound
tags:
- Company
- Agriculture
- AgTech
- Biologicals
- Crop Nutrition
- Soil Health
- Fertilizer
- Plant Breeding
- Sustainability
website: https://www.sound.ag/
---
