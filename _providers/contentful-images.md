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
api_count: 1
apis:
- description: Used to retrieve and apply transformations to images
  name: Contentful Images
  slug: contentful-images
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/contentful-images/security/contentful-images-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/contentful-images-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/contentful-images/security/contentful-images-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/contentful-images-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/contentful-images/security/contentful-images-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contentful-images-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.contentful.com/developers/docs/references/images-api/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://www.contentful.com/blog/
- group: other
  href: https://artifacts.apis.io/contentful-images/compliance/contentful-images-compliance.yml
  title: ''
  type: Attestations
  url: compliance/contentful-images-compliance.yml
created: '2026-05-28'
description: Used to retrieve and apply transformations to images
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/contentful-images.png
layout: provider
modified: '2026-05-28'
name: Contentful Images
nav: Providers
network: true
overview: 'Contentful Images is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Development and Public APIs.


  Contentful Images'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    base: 8.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.12
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 39.3
    operational_transparency: 9.5
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/contentful-images/contentful-images-2026-06-20T174926.png
security:
- kind: domain-security
  name: Contentful Images Domain Security
  slug: contentful-images-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Contentful Images Vulnerability Disclosure
  slug: contentful-images-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Contentful Images Trust Center
  slug: contentful-images-trust-center
  summary_line: SOC 2, ISO 27001
slug: contentful-images
tags:
- Development
- Public APIs
website: https://www.contentful.com/developers/docs/references/images-api/
---
