---
access_model:
  confidence: medium
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Netflix Open Connect is the purpose-built content delivery network that delivers Netflix streaming traffic. The Open Connect program provides partner ISPs with embedded appliances and peering arrangem
  name: Netflix Open Connect
  slug: netflix-open-connect
artifact_total: 8
asyncapis:
- description: ''
  name: Netflix Webhooks
  slug: netflix-webhooks
common:
- group: design
  href: https://artifacts.apis.io/netflix/asyncapi/netflix-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/netflix-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/netflix/authentication/netflix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/netflix-authentication.yml
- group: design
  href: https://artifacts.apis.io/netflix/conformance/netflix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/netflix-conformance.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hackerone.com/en/articles/8509950-response-program-setup
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/netflix
- group: auth
  href: https://artifacts.apis.io/netflix/well-known/netflix-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/netflix-security.txt
- group: auth
  href: https://artifacts.apis.io/netflix/well-known/netflix-netflix-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/netflix-netflix-security.txt
- group: agent
  href: https://artifacts.apis.io/netflix/well-known/netflix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netflix-well-known.yml
- group: other
  href: https://artifacts.apis.io/netflix/hosts/netflix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netflix-hosts.yml
- group: build
  href: https://artifacts.apis.io/netflix/integrations/netflix-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/netflix-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/netflix/packages/netflix-packages.yml
  title: ''
  type: SDKs
  url: packages/netflix-packages.yml
- group: build
  href: https://artifacts.apis.io/netflix/packages/netflix-packages.yml
  title: ''
  type: Packages
  url: packages/netflix-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.netflix.com/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.netflix.com/en/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://about.netflix.com/en/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://help.netflix.com/
- group: commercial
  href: https://artifacts.apis.io/netflix/plans/netflix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netflix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/netflix/rate-limits/netflix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/netflix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/netflix/finops/netflix-finops.yml
  title: ''
  type: FinOps
  url: finops/netflix-finops.yml
- group: auth
  href: https://artifacts.apis.io/netflix/security/netflix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/netflix-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/netflix/security/netflix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netflix-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/netflix
- group: company
  title: ''
  type: Website
  url: https://www.netflix.com
- group: other
  title: ''
  type: Open Connect
  url: https://openconnect.netflix.com/
- group: company
  title: ''
  type: TechBlog
  url: https://netflixtechblog.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Netflix
- group: operate
  title: ''
  type: Partner Help Center
  url: https://partnerhelp.netflixstudios.com/
- group: company
  title: ''
  type: Jobs
  url: https://jobs.netflix.com/
- group: company
  title: ''
  type: About
  url: https://about.netflix.com/
coverage:
  checked: '2026-12-10'
  detail: Help Center pages are HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://help.netflix.com/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-21'
description: Netflix is a global streaming entertainment service that delivers movies, series, documentaries and games to over half a billion subscribers in more than 190 countries. The company operates a massive content delivery network and offers partner programs such as Open Connect for ISP CDN integration and device certification for manufacturers embedding the Netflix application. Its corporate site highlights its innovation, culture, leadership, history and future vision, emphasizing its role in entertaining the world.
finops:
- has_sources: true
  method: generated
  name: Netflix Finops
  primary_unit: ''
  service_category: Media + CDN
  slug: netflix-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/netflix.png
layout: provider
modified: '2026-07-25'
name: Netflix
nav: Providers
network: true
overview: 'Netflix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CDN, Content Delivery, Device Certification, Entertainment, and Media.


  The Netflix catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Netflix''s developer surface includes authentication, getting-started guide, support, documentation, and 25 more developer resources.'
plans:
- name: Netflix Plans Pricing
  plan_count: 2
  slug: netflix-plans-pricing
press:
- date: ''
  title: Netflix goes 'all in' on generative AI as entertainment ...
  url: https://www.reddit.com/r/technology/comments/1od4h2j/netflix_goes_all_in_on_generative_ai_as/
- date: ''
  title: Netflix 'all in' on leveraging AI in its streaming platform
  url: https://www.cnbc.com/2025/10/22/netflix-all-in-on-leveraging-ai-in-its-streaming-platform.html
- date: ''
  title: Using Generative AI in Content Production
  url: https://partnerhelp.netflixstudios.com/hc/en-us/articles/43393929218323-Using-Generative-AI-in-Content-Production
- date: ''
  title: Machine Learning
  url: https://research.netflix.com/research-area/machine-learning
- date: ''
  title: Netflix aims to be an innovator in using AI in the creative ...
  url: https://www.instagram.com/reel/DXNX3-8DBcV/?hl=en
random_paper: 2
rate_limits:
- limit_count: 2
  name: Netflix Rate Limits
  slug: netflix-rate-limits
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    base: 32.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.61
  coverage:
    artifact_dirs: 19
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 44.2
    discoverability: 58.9
    operational_transparency: 26.2
  previous_composite: 34.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/netflix/netflix-2026-06-20T190152.png
security:
- kind: authentication
  name: Netflix Authentication
  slug: netflix-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Netflix Domain Security
  slug: netflix-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Netflix Vulnerability Disclosure
  slug: netflix-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: netflix
tags:
- CDN
- Content Delivery
- Device Certification
- Entertainment
- Media
- Netflix
- Open Connect
- Streaming
- Fortune 500
website: https://www.netflix.com
---
