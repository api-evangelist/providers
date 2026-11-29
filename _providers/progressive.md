---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Progressive Agentic Access
  operation_count: 7
  slug: progressive-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.progressive.com
  baseurl_source: declared
  description: Generate and manage certificates of insurance.
  name: Progressive Certificates API
  slug: progressive-certificates-api
- baseURL: https://api.progressive.com
  baseurl_source: declared
  description: Manage driver profiles for quoting.
  name: Progressive Drivers API
  slug: progressive-drivers-api
- baseURL: https://api.progressive.com
  baseurl_source: declared
  description: Retrieve policy information for certificate generation.
  name: Progressive Policies API
  slug: progressive-policies-api
- baseURL: https://api.progressive.com
  baseurl_source: declared
  description: Create and retrieve auto insurance quotes.
  name: Progressive Quotes API
  slug: progressive-quotes-api
- baseURL: https://api.progressive.com
  baseurl_source: declared
  description: Manage vehicle information for quoting.
  name: Progressive Vehicles API
  slug: progressive-vehicles-api
- description: Returns an estimated auto insurance rate from consumer-supplied vehicle and driver data; partners embed the quote flow directly inside their own product surfaces and complete the policy purchase end-t
  name: Embedded Direct Quoting API
  slug: embedded-direct-quoting
- description: Generates or retrieves a certificate of insurance (COI) for a Progressive commercial policy; used by lenders, brokers, and operations platforms that need real-time proof-of-coverage documents.
  name: Certificate of Insurance API
  slug: certificate-of-insurance
- description: Quoting product for commercial auto policies; enables partners to surface Progressive commercial-lines coverage and rate options within their onboarding or fleet-management flows.
  name: Commercial Auto Quoting API
  slug: commercial-auto-quoting
artifact_total: 22
collections:
- collection_type: open
  name: Progressive Auto Quote API
  slug: open-progressive-auto-quote-api
- collection_type: open
  name: Progressive Certificate of Insurance API
  slug: open-progressive-certificate-of-insurance-api
- collection_type: open
  name: Progressive Auto Quote Certificates API
  slug: open-progressive-certificates-api
- collection_type: open
  name: Progressive Auto Quote Certificates Drivers API
  slug: open-progressive-drivers-api
- collection_type: open
  name: Progressive Auto Quote Certificates Policies API
  slug: open-progressive-policies-api
- collection_type: open
  name: Progressive Auto Quote Certificates Quotes API
  slug: open-progressive-quotes-api
- collection_type: open
  name: Progressive Auto Quote Certificates Vehicles API
  slug: open-progressive-vehicles-api
common:
- group: commercial
  href: https://artifacts.apis.io/progressive/plans/progressive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/progressive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/progressive/rate-limits/progressive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/progressive-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/progressive/finops/progressive-finops.yml
  title: ''
  type: FinOps
  url: finops/progressive-finops.yml
- group: other
  href: https://artifacts.apis.io/progressive/capabilities/progressive-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/progressive-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/progressive/agentic-access/progressive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/progressive-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/progressive/security/progressive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/progressive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/progressive/authentication/progressive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/progressive-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-progressive-corporation
- group: start
  title: ''
  type: Portal
  url: https://developer.progressive.com/s/
- group: company
  title: ''
  type: Website
  url: https://www.progressive.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Progressive-Insurance
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.progressive.com/
created: '2026-03-21'
description: The Progressive Corporation is one of the largest providers of car insurance in the United States, also offering personal and commercial auto, home, renters, boat, motorcycle, and other insurance products. Progressive operates a developer portal at developer.progressive.com offering APIs for auto insurance quoting, certificate of insurance generation, and agent portal integrations.
finops:
- has_sources: true
  method: generated
  name: Progressive Finops
  primary_unit: ''
  service_category: Insurance
  slug: progressive-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/progressive.png
layout: provider
modified: '2026-05-19'
name: Progressive
nav: Providers
network: true
overview: 'Progressive publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Certificates API, Drivers API, Policies API, and 5 more. Tagged areas include Auto Insurance, Commercial Insurance, Embedded Insurance, Insurance, and Quoting.


  The Progressive catalog on APIs.io includes 1 Spectral governance ruleset.


  Progressive''s developer surface includes authentication, developer portal, and 10 more developer resources.'
plans:
- name: Progressive Plans Pricing
  plan_count: 1
  slug: progressive-plans-pricing
press:
- date: ''
  title: Progressive CEO Tricia Griffith Prioritizes AI for Strategic ...
  url: https://www.linkedin.com/posts/ron-arnold-40723644_progressive-investors-hear-about-ai-strategies-activity-7440542524496228352-TMwt
- date: ''
  title: Progressive Insurance® Imagines a World Where Animals ...
  url: https://progressive.mediaroom.com/news-releases/?item=122548
- date: ''
  title: Artificial Intelligence at Progressive Insurance - Two Use ...
  url: https://emerj.com/artificial-intelligence-at-progressive-insurance/
- date: ''
  title: 'How Progressive is thinking about AI. #progressive ...'
  url: https://www.instagram.com/reel/DXIYDGDDamB/
- date: ''
  title: Progressive Insurance tests limits of AI-generated ads
  url: https://www.thedrum.com/news/progressive-insurance-tests-limits-ai-generated-ads-and-learns-when-pull-back
random_paper: 13
rate_limits:
- limit_count: 1
  name: Progressive Rate Limits
  slug: progressive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Progressive API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: progressive-rules
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.7
      facet: regulatory
      mean: 16.6
      score: 5.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.91
  coverage:
    artifact_dirs: 19
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 50.7
    developer_ergonomics: 31.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 25.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/progressive/progressive-2026-06-20T192149.png
security:
- kind: authentication
  name: Progressive Authentication
  slug: progressive-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Progressive Domain Security
  slug: progressive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: progressive
tags:
- Auto Insurance
- Commercial Insurance
- Embedded Insurance
- Insurance
- Quoting
- Fortune 500
- Property and Casualty
website: https://www.progressive.com/
---
