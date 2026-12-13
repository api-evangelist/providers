---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: Search and retrieve royalty-free images, illustrations, and vectors. Filter by category, image type, orientation, color, and more. Returns image URLs at multiple resolutions.
  name: Pixabay Image API
  slug: images
- description: Search and retrieve royalty-free videos with multiple resolutions (large, medium, small, tiny) and dimensions metadata.
  name: Pixabay Video API
  slug: videos
artifact_total: 7
common:
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/pixabay
- group: other
  href: https://artifacts.apis.io/pixabay/hosts/pixabay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pixabay-hosts.yml
- group: build
  href: https://artifacts.apis.io/pixabay/integrations/pixabay-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pixabay-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pixabay/vendors/pixabay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pixabay-vendors.yml
- group: build
  href: https://artifacts.apis.io/pixabay/packages/pixabay-packages.yml
  title: ''
  type: SDKs
  url: packages/pixabay-packages.yml
- group: build
  href: https://artifacts.apis.io/pixabay/packages/pixabay-packages.yml
  title: ''
  type: Packages
  url: packages/pixabay-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://pixabay.com/blog/
- group: auth
  href: https://artifacts.apis.io/pixabay/security/pixabay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pixabay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pixabay/security/pixabay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixabay-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pixabay
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pixabay
- group: company
  title: ''
  type: Website
  url: https://pixabay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pixabay.com/api/docs/
- group: commercial
  href: https://artifacts.apis.io/pixabay/plans/pixabay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pixabay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pixabay/rate-limits/pixabay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pixabay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pixabay/finops/pixabay-finops.yml
  title: ''
  type: FinOps
  url: finops/pixabay-finops.yml
coverage:
  checked: '2026-12-10'
  detail: Pixabay API requires an API key for all requests, preventing public access to the contract.
  evidence:
  - status: 200
    url: https://pixabay.com/api/docs/
  reason: auth-required
  state: gated
created: '2026-05-08'
description: Pixabay is a free stock images, videos, illustrations, vectors, and music platform. The Pixabay API offers a public REST API for searching and retrieving free media assets. Authentication is via API key obtained on free signup.
finops:
- has_sources: true
  method: generated
  name: Pixabay Finops
  primary_unit: ''
  service_category: Stock Media
  slug: pixabay-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pixabay.png
layout: provider
modified: '2026-10-06'
name: Pixabay
nav: Providers
network: true
overview: 'Pixabay is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Stock Media, Image, Video, Illustrations, and Free.


  Pixabay''s developer surface includes engineering blog and 15 more developer resources.'
plans:
- name: Pixabay Plans Pricing
  plan_count: 1
  slug: pixabay-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Pixabay Rate Limits
  slug: pixabay-rate-limits
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 15.1
      score: 11.8
      weight: 0.15
    base: 15.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.03
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 13.7
  provenance:
    conformance: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pixabay/pixabay-2026-06-20T191736.png
security:
- kind: domain-security
  name: Pixabay Domain Security
  slug: pixabay-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Pixabay Vulnerability Disclosure
  slug: pixabay-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: pixabay
tags:
- Stock Media
- Image
- Video
- Illustrations
- Free
- Search
website: https://pixabay.com/
---
