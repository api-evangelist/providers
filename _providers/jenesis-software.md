---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/jenesis-software/security/jenesis-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jenesis-software-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jenesis-software
- group: company
  title: ''
  type: Website
  url: https://www.jenesissoftware.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.jenesissoftware.com/integrations/
- group: other
  title: ''
  type: X
  url: https://twitter.com/jenesissoftware
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/JenesisSoftware
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Jenesissoftware
- group: company
  title: ''
  type: Blog
  url: https://www.jenesissoftware.com/blog/
created: '2026-07-10'
description: Jenesis Software is a web-based insurance agency management system (AMS) for independent property and casualty agencies, offering client and policy management, ACORD forms, carrier downloads (IVANS/Ebix), comparative rating, two-way email and texting, commission tracking, receipts and payments, e-signature, and reporting. Jenesis does NOT publish a public, self-serve developer API. Integration with outside systems is delivered through vendor-built connectors and partner platforms - Zapier (via JenesisLink), IVANS/Ebix ACORD carrier downloads, comparative raters (Zywave/TurboRater), DocuSign, QuickBooks, RingCentral, Twilio, and payment processors - each arranged and provisioned through Jenesis rather than exposed as documented REST endpoints. The API areas listed here are modeled from Jenesis's published product capabilities and integration surface; they do not reflect a documented public API and their endpoints are not published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jenesis-software.png
layout: provider
modified: '2026-07-25'
name: Jenesis Software
nav: Providers
network: true
overview: 'Jenesis Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Agency Management System, Insurtech, Property and Casualty, and Policy Management.


  Jenesis Software''s developer surface includes documentation, YouTube channel, engineering blog, and 5 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.09
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jenesis-software/jenesis-software-2026-07-25T223132.png
security:
- kind: domain-security
  name: Jenesis Software Domain Security
  slug: jenesis-software-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jenesis-software
tags:
- Insurance
- Agency Management System
- Insurtech
- Property and Casualty
- Policy Management
- ACORD
- Carrier Downloads
website: https://www.jenesissoftware.com/
---
