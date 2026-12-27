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
api_count: 5
apis:
- description: Every Condé Nast brand site serves a top-level RSS 2.0 feed at `/feed/rss` covering the brand's most recent published articles, with Dublin Core (`dc:creator`, `dc:publisher`, `dc:subject`), Media RSS
  name: Condé Nast Brand RSS Feeds
  slug: brand-rss-feeds
- description: Every published article on every Condé Nast brand site embeds schema.org structured data as `<script type="application/ld+json">` blocks in the page head. The primary block is a `NewsArticle` carrying
  name: Condé Nast Article JSON-LD
  slug: article-json-ld
- description: Each brand site exposes an XML sitemap index at `/sitemap.xml` pointing to per-month sub-sitemaps (e.g. `/sitemap-2026-05.xml`). Sub-sitemaps list every URL published that month with `<lastmod>` times
  name: Condé Nast Brand Sitemap Index
  slug: brand-sitemaps
- description: 'Copilot is Condé Nast''s internally-developed editorial platform that powers every brand site. Surface evidence in the open: the GitHub repository `CondeNast/copilot-util` is described as "Condé Nast —'
  name: Condé Nast Copilot CMS (internal)
  slug: copilot-cms
- description: 'Condé Nast Entertainment, launched in 2011, develops film, TV, social and digital video, and VR. Video is distributed off-platform via brand-owned YouTube channels (WIRED, Vogue, GQ, Vanity Fair, Bon '
  name: Condé Nast Entertainment Video Distribution
  slug: video-distribution
artifact_total: 11
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/CondeNast/copilot-util/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/CondeNast/copilot-util/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/conde-nast/security/conde-nast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conde-nast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.condenast.com
- group: company
  title: ''
  type: About
  url: https://www.condenast.com/about
- group: other
  title: ''
  type: Brands
  url: https://www.condenast.com/brands
- group: company
  title: ''
  type: Newsroom
  url: https://www.condenast.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.condenast.com/careers
- group: other
  title: Content & syndication enquiries (no self-serve developer portal)
  type: ContentLicensing
  url: https://www.condenast.com/contact
- group: build
  title: 142 public repos as of May 2026 — mostly tooling, Puppet modules, Ember/React utilities, hackathon repos and the Copilot utilities; no public APIs.
  type: GitHubOrganization
  url: https://github.com/CondeNast
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/conde-nast
- group: other
  title: Advance Publications (private holding company of S.I. Newhouse family)
  type: ParentOrganization
  url: https://www.advance.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.condenast.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.condenast.com/user-agreement
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.condenast.com/cookies-policy
- group: company
  title: ''
  type: Blog
  url: https://www.wired.com/feed/rss
- group: other
  title: ''
  type: Brands
  url: ''
- group: other
  title: ''
  type: ContentSurfaces
  url: ''
- group: other
  title: ''
  type: NoPublicAPI
  url: ''
- group: other
  title: ''
  type: Scale
  url: ''
- group: commercial
  href: https://artifacts.apis.io/conde-nast/terms/conde-nast-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conde-nast-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conde-nast/privacy/conde-nast-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conde-nast-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conde-nast/eligibility/conde-nast-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conde-nast-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/conde-nast/ai-preferences/conde-nast-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/conde-nast-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/conde-nast/data-license/conde-nast-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conde-nast-data-license.yml
created: '2026-05-23'
description: Condé Nast is a global media company owned by Advance Publications that produces editorial content across more than two dozen iconic brands — Vogue, GQ, The New Yorker, Wired, Vanity Fair, Bon Appétit, Architectural Digest, Pitchfork, Allure, Glamour, Self, Teen Vogue, Condé Nast Traveler, Epicurious, Tatler, House & Garden, The World of Interiors, Ars Technica, Vogue Business, La Cucina Italiana and Johansens. Public content surfaces are not a developer API but a federated set of brand-level RSS feeds, schema.org NewsArticle JSON-LD on every article, monthly XML sitemaps, syndicated video on YouTube and OTT, and a private editorial CMS (internally known as Copilot) that powers all sites.
examples:
- key_count: 14
  name: Epicurious Recipe Example
  slug: epicurious-recipe-example
- key_count: 15
  name: Wired Article Example
  slug: wired-article-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/conde-nast.png
json_schemas:
- name: Condé Nast Article
  property_count: 17
  slug: conde-nast-article
jsonld:
- class_count: 20
  name: Conde Nast Context
  property_count: 7
  slug: conde-nast-context
layout: provider
modified: '2026-05-23'
name: Condé Nast
nav: Providers
network: true
overview: 'Condé Nast is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Publishing, Magazines, News, and Journalism.


  The Condé Nast catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Condé Nast''s developer surface includes engineering blog and 20 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Condé Nast — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: conde-nast-jsonschema-spectral-rules
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    - against: base
      contribution: -2.01
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 20.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.14
  coverage:
    artifact_dirs: 15
    catalog_earned: 46.3
    catalog_earned_first_party: 0.0
    catalog_gap: 68.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Condé Nast Domain Security
  slug: conde-nast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: conde-nast
tags:
- Media
- Publishing
- Magazines
- News
- Journalism
- RSS
- Video
- JSON-LD
- Schema.org
website: https://www.condenast.com
---
