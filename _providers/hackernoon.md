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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/hackernoon/security/hackernoon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hackernoon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hackernoon.com
- group: company
  title: ''
  type: Blog
  url: https://hackernoon.com
- group: company
  title: ''
  type: BlogRSS
  url: https://hackernoon.com/feed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hackernoon
- group: start
  title: ''
  type: SignUp
  url: https://hackernoon.com/p/publish
- group: commercial
  title: ''
  type: Pricing
  url: https://business.hackernoon.com/business-blogging
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hackernoon.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hackernoon.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hackernoon.com
- group: operate
  title: ''
  type: Support
  url: https://help.hackernoon.com
- group: agent
  href: https://artifacts.apis.io/hackernoon/llms/hackernoon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hackernoon-llms.txt
- group: build
  href: https://artifacts.apis.io/hackernoon/packages/hackernoon-packages.yml
  title: ''
  type: Packages
  url: packages/hackernoon-packages.yml
- group: design
  href: https://artifacts.apis.io/hackernoon/components/hackernoon-components.yml
  title: ''
  type: Components
  url: components/hackernoon-components.yml
- group: design
  href: https://artifacts.apis.io/hackernoon/conformance/hackernoon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hackernoon-conformance.yml
- group: design
  href: https://artifacts.apis.io/hackernoon/lifecycle/hackernoon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hackernoon-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/hackernoon/plans/hackernoon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hackernoon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hackernoon/rate-limits/hackernoon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hackernoon-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/hackernoon/well-known/hackernoon-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/hackernoon-well-known.yml
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/hackernoon-stock
- group: commercial
  href: https://artifacts.apis.io/hackernoon/terms/hackernoon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hackernoon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hackernoon/privacy/hackernoon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hackernoon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hackernoon/eligibility/hackernoon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hackernoon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hackernoon/ai-preferences/hackernoon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hackernoon-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hackernoon/cuttlefish-agent-skills
coverage:
  checked: '2026-08-22'
  detail: HackerNoon is a publisher, not an API provider — it runs no developer portal and its own llms.txt lists a "Live content feed API" as coming in Q3 2026, so the only machine-readable surfaces are llms.txt, robots.txt, RSS and sitemaps.
  evidence:
  - status: 200
    url: https://hackernoon.com/llms.txt
  - status: 308
    url: https://hackernoon.com/openapi.json
  - status: 403
    url: https://api.hackernoon.com/openapi.json
  - status: 404
    url: https://hackernoon.com/.well-known/agent-card.json
  - status: 308
    url: https://hackernoon.com/ai-licensing
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: 'HackerNoon is an independent technology publishing platform and community CMS, founded in 2016 by David Smooke and headquartered in Edwards, Colorado. It operates a free, open library of more than 150,000 practitioner-authored, human-edited technology stories from 35,000+ contributing engineers, covering AI, software engineering, Web3, cybersecurity, startups and science, and serves roughly 3-4 million monthly readers. The company builds and open-sources the publishing software behind the site — the Chowa collaborative editor, the Pixel Icon Library, the HackerNoon pixel font and the Editing Protocol — and monetises through business blogging credits, targeted ads, newsletters and AI content licensing. HackerNoon publishes no public API: probed on 2026-08-22, it serves no OpenAPI, GraphQL, MCP or A2A surface. Its machine-readable surface is a content and AI-access one — an llms.txt, a per-crawler robots.txt policy, RSS feeds and sitemaps — with a "live content feed API" advertised
  in llms.txt as coming in Q3 2026 and not yet shipped.'
image: https://cdn.hackernoon.com/images/hn.webp
layout: provider
modified: '2026-08-22'
name: Hackernoon
nav: Providers
network: true
overview: 'Hackernoon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Publishing, Content, and Technology.


  Hackernoon''s developer surface includes engineering blog, signup flow, pricing, support, and 21 more developer resources.'
plans:
- name: Hackernoon Plans Pricing
  plan_count: 0
  slug: hackernoon-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Hackernoon Rate Limits
  slug: hackernoon-rate-limits
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 19.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.22
  coverage:
    artifact_dirs: 18
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 10.9
    discoverability: 55.4
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 19.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hackernoon/hackernoon-2026-09-02T145648.png
security:
- kind: domain-security
  name: Hackernoon Domain Security
  slug: hackernoon-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hackernoon
tags:
- Company
- Media
- Publishing
- Content
- Technology
- Developer Community
- AI Licensing
- Open Source
- Syndication
- Content Licensing
website: https://hackernoon.com
---
