---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Gutendex is a JSON web API for Project Gutenberg ebook metadata. It provides access to the catalog of 75,000+ public domain books with filtering by language, copyright status, topic, author lifespan, '
  name: Gutendex API
  slug: gutendex
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/gutenberg/security/gutenberg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gutenberg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gutenberg.org/
- group: docs
  title: ''
  type: Documentation
  url: https://gutendex.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/gutenbergtools
- group: company
  title: ''
  type: Blog
  url: https://www.gutenberg.org/help/
- group: commercial
  title: ''
  type: Pricing
  url: https://gutendex.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.gutenberg.org/
- group: other
  title: ''
  type: X
  url: https://twitter.com/gutenberg_org
- group: commercial
  href: https://artifacts.apis.io/gutenberg/plans/gutenberg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gutenberg-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gutenberg/rate-limits/gutenberg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gutenberg-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gutenberg/finops/gutenberg-finops.yml
  title: ''
  type: FinOps
  url: finops/gutenberg-finops.yml
created: '2026-06-13'
description: Project Gutenberg is a free ebook library providing access to over 75,000 public domain books via the Gutendex REST API. The API enables developers to search and retrieve bibliographic metadata for books and authors, filter by language, copyright status, topic, and MIME type, and access download links for multiple formats including EPUB, Kindle, HTML, and plain text. Project Gutenberg has pioneered free ebooks since 1971 and the Gutendex API makes its catalog programmatically accessible via a simple JSON REST interface with no authentication required.
finops:
- has_sources: false
  method: generated
  name: Project Gutenberg Finops
  primary_unit: ''
  service_category: ''
  slug: gutenberg-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gutenberg.png
layout: provider
modified: '2026-06-13'
name: Project Gutenberg
nav: Providers
network: true
overview: 'Project Gutenberg is listed with 1 API on the [APIs.io](https://apis.io/) network: Gutendex API. Tagged areas include Books, Ebooks, Public Domain, Literature, and Library.


  Project Gutenberg''s developer surface includes documentation, engineering blog, pricing, and 8 more developer resources.'
plans:
- name: Project Gutenberg Plans Pricing
  plan_count: 2
  slug: gutenberg-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Project Gutenberg Rate Limits
  slug: gutenberg-rate-limits
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.76
      facet: regulatory
      mean: 18.4
      score: 0.0
      weight: 0.15
    base: 22.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 19.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gutenberg/gutenberg-2026-06-20T182441.png
security:
- kind: domain-security
  name: Project Gutenberg Domain Security
  slug: gutenberg-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gutenberg
tags:
- Books
- Ebooks
- Public Domain
- Literature
- Library
- Metadata
- EPUB
website: https://www.gutenberg.org/
---
