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
api_count: 1
apis:
- description: Serverless HTTP endpoints that render SVG cards (GitHub stats, top languages, repository pin, gist and WakaTime cards) from GitHub data, called with GET query parameters and embedded as images in Mark
  name: GitHub ReadMe Stats
  slug: github-readme-stats
artifact_total: 4
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.urlencoder.org/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.urlencoder.org/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.urlencoder.org/
- group: auth
  href: https://artifacts.apis.io/github-readme-stats/security/github-readme-stats-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/github-readme-stats-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/github-readme-stats/security/github-readme-stats-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/github-readme-stats-vulnerability-disclosure.yml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/anuraghazra/github-readme-stats#readme
- group: company
  title: ''
  type: Website
  url: https://github.com/anuraghazra/github-readme-stats
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/anuraghazra/github-readme-stats/blob/master/SECURITY.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/anuraghazra/github-readme-stats/blob/master/LICENSE
- group: design
  href: https://artifacts.apis.io/github-readme-stats/conventions/github-readme-stats-conventions.yml
  title: ''
  type: Conventions
  url: conventions/github-readme-stats-conventions.yml
- group: other
  href: https://artifacts.apis.io/github-readme-stats/hosts/github-readme-stats-hosts.yml
  title: ''
  type: Hosts
  url: hosts/github-readme-stats-hosts.yml
- group: other
  href: https://artifacts.apis.io/github-readme-stats/vendors/github-readme-stats-vendors.yml
  title: ''
  type: Vendors
  url: vendors/github-readme-stats-vendors.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/anuraghazra/github-readme-stats
- group: operate
  title: ''
  type: Support
  url: https://github.com/anuraghazra/github-readme-stats/issues
coverage:
  checked: '2026-11-12'
  detail: The five SVG-card GET endpoints (/api, /api/pin, /api/top-langs, /api/gist, /api/wakatime) are documented only as README prose on github.com, with no OpenAPI anywhere, and the public instance github-readme-stats.vercel.app answered 503 to every probe.
  evidence:
  - status: 200
    url: https://github.com/anuraghazra/github-readme-stats
  - status: 503
    url: https://github-readme-stats.vercel.app/api?username=anuraghazra
  - status: 503
    url: https://github-readme-stats.vercel.app/openapi.json
  - status: 404
    url: https://registry.npmjs.org/github-readme-stats
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: GitHub ReadMe Stats is an open-source (MIT) project by Anurag Hazra that dynamically generates SVG statistics cards for GitHub profile READMEs. It exposes GET endpoints for stats, top languages, repository pins, gists and WakaTime cards, served from a best-effort public Vercel instance and designed to be self-hosted on Vercel or run through a GitHub Actions workflow.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/github-readme-stats.png
layout: provider
modified: '2026-11-05'
name: GitHub ReadMe Stats
nav: Providers
network: true
overview: 'GitHub ReadMe Stats is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Badges, Developer Tools, GitHub, Open Source, and Open Source Projects.


  GitHub ReadMe Stats'' developer surface includes documentation, support, and 13 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 0
  name: GitHub ReadMe Stats Rate Limits
  slug: github-readme-stats-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 17.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/github-readme-stats/github-readme-stats-2026-06-20T181844.png
security:
- kind: domain-security
  name: GitHub ReadMe Stats Domain Security
  slug: github-readme-stats-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GitHub ReadMe Stats Vulnerability Disclosure
  slug: github-readme-stats-vulnerability-disclosure
  summary_line: contact published
slug: github-readme-stats
tags:
- Badges
- Developer Tools
- GitHub
- Open Source
- Open Source Projects
- Profile README
- Public APIs
- SVG
website: https://dev.urlencoder.org/
---
