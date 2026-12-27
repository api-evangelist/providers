---
access_model:
  confidence: medium
  label: Contact Sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://markerly.com/contact-us
  - https://markerly.com/pricing
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
api_count: 1
apis:
- description: A first-party FFmpeg media-processing microservice Markerly runs on Google Cloud Run. It exposes two documented JSON/HTTP operations — a health check and a thumbnail generator that renders a JPEG fram
  name: Markerly Media Processor
  slug: media-processor
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://markerly.com
- group: company
  title: ''
  type: Blog
  url: https://markerly.com/news
- group: operate
  title: ''
  type: Support
  url: https://markerly.com/contact-us
- group: agent
  href: https://artifacts.apis.io/markerly/llms/markerly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/markerly-llms.txt
- group: auth
  href: https://artifacts.apis.io/markerly/security/markerly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/markerly-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Markerly
- group: commercial
  title: ''
  type: TermsOfService
  url: https://markerly.com/msa
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://markerly.com/tos
- group: start
  title: ''
  type: SignUp
  url: https://markerly.creatorsaurus.com/register
- group: start
  title: ''
  type: Login
  url: https://markerly.creatorsaurus.com/login
- group: operate
  href: https://artifacts.apis.io/markerly/rate-limits/markerly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/markerly-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/markerly/errors/markerly-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/markerly-error-codes.yml
- group: auth
  href: https://artifacts.apis.io/markerly/authentication/markerly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/markerly-authentication.yml
- group: design
  href: https://artifacts.apis.io/markerly/conventions/markerly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/markerly-conventions.yml
- group: design
  href: https://artifacts.apis.io/markerly/conformance/markerly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/markerly-conformance.yml
- group: design
  href: https://artifacts.apis.io/markerly/lifecycle/markerly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/markerly-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/markerly/plans/markerly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/markerly-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/markerly/terms/markerly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/markerly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/markerly/privacy/markerly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/markerly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/markerly/eligibility/markerly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/markerly-eligibility.yml
created: '2026-07-17'
description: 'Markerly is a full-service influencer marketing agency, running creator campaigns since 2012 across strategy, vetted-creator sourcing, content, activation, and real-time measurement. Two specialties set the Austin, Texas agency apart: influencer campaigns for government agencies, public health, and nonprofits (advocacy), and bilingual/multicultural creator campaigns. Markerly runs its creator network and client reporting on its own platform — a creator portal at markerly.creatorsaurus.com and a social-account connect app at api.markerly.com that links Instagram, Facebook Pages, and TikTok accounts — and it operates one publicly reachable first-party HTTP service, the Media Processor microservice on Google Cloud Run, whose source, endpoints, rate limits, and error envelope are published openly in the company''s own GitHub organization. Markerly publishes no OpenAPI, no developer portal, and no self-serve API program; per third-party reviews, API access for external integrations
  is bundled into its white-label platform tier rather than sold as a standalone product.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/markerly.png
layout: provider
modified: '2026-08-12'
name: Markerly
nav: Providers
network: true
overview: 'Markerly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Influencer Marketing, Marketing, Creator Economy, and Advertising.


  Markerly''s developer surface includes engineering blog, support, signup flow, authentication, and 16 more developer resources.'
plans:
- name: Markerly Plans Pricing
  plan_count: 0
  slug: markerly-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Markerly Rate Limits
  slug: markerly-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 13.3
      score: 18.7
      weight: 0.15
    base: 23.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.53
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 24.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/markerly/markerly-2026-07-25T230243.png
security:
- kind: authentication
  name: Markerly Authentication
  slug: markerly-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Markerly Domain Security
  slug: markerly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: markerly
tags:
- Company
- Influencer Marketing
- Marketing
- Creator Economy
- Advertising
- Social Media
- Advocacy
- Media Processing
- Public Sector
website: https://markerly.com
---
