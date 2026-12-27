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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/coco/security/coco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coco-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coco/llms/coco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coco-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.cocodelivery.com/
- group: company
  title: ''
  type: About
  url: https://www.cocodelivery.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.cocodelivery.com/blog
- group: company
  title: ''
  type: Press
  url: https://www.cocodelivery.com/press
- group: operate
  title: ''
  type: Support
  url: https://www.cocodelivery.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cocodelivery.com/merchant-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cocodelivery.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cocorobotics
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/cocodelivery
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cocodelivery/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/CocoRobotics
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/coco.robot/
- group: commercial
  href: https://artifacts.apis.io/coco/terms/coco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coco/privacy/coco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coco-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coco/eligibility/coco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coco-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/coco/data-license/coco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coco-data-license.yml
coverage:
  checked: '2026-08-09'
  detail: Coco has no developer surface at all — the 39-page Framer marketing site 404s on /developers and /api, no docs/developer/api subdomain resolves, and the only API host in its own code (api.cyanbot.com, hard-coded in the track.cocodelivery.com order-tracker bundle) is now NXDOMAIN; merchants reach Coco through Uber Eats, DoorDash, Wolt and Olo Dispatch rather than through a Coco API.
  evidence:
  - status: 404
    url: https://www.cocodelivery.com/developers
  - status: 404
    url: https://www.cocodelivery.com/api
  - status: 404
    url: https://www.cocodelivery.com/.well-known/api-catalog
  - status: 404
    url: https://www.cocodelivery.com/llms.txt
  - status: 0
    url: https://api.cyanbot.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-08-09'
description: 'Coco Robotics is a Santa Monica, California urban robotics company operating a fleet of zero-emission, remotely-supervised sidewalk delivery robots ("Cocobots") for last-mile food, grocery and retail delivery. Merchants do not integrate with Coco directly: Coco is consumed as a delivery service provider through Uber Eats, DoorDash, Wolt and Olo Dispatch, and the company publishes no developer portal, API documentation, SDKs or webhooks of its own. Its public software surface is limited to a marketing site, a customer order-tracking web app, and a GitHub organization of forked ROS and infrastructure tooling.'
image: https://framerusercontent.com/assets/7ibf2PeV3erFTPA5Cn1q9XrTE.jpg
layout: provider
modified: '2026-08-09'
name: Coco Robotics
nav: Providers
network: true
overview: 'Coco Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Delivery, Logistics, and Last Mile Delivery.


  Coco Robotics'' developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coco/coco-2026-09-02T145116.png
security:
- kind: domain-security
  name: Coco Robotics Domain Security
  slug: coco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coco
tags:
- Company
- Robotics
- Delivery
- Logistics
- Last Mile Delivery
- Autonomous Vehicles
- Urban Mobility
- Food Delivery
- Advertising
- Fleet Management
website: https://www.cocodelivery.com/
---
