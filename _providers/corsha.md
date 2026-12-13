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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Corsha provides an Industrial Identity Security Platform API documented at https://docs.corsha.com/.
  name: Corsha API
  slug: corsha-api
artifact_total: 2
common:
- group: docs
  title: ''
  type: Documentation
  url: https://docs.corsha.com/
- group: other
  href: https://artifacts.apis.io/corsha/hosts/corsha-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corsha-hosts.yml
- group: other
  href: https://artifacts.apis.io/corsha/vendors/corsha-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corsha-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://corsha.com/press-releases/tag/news
- group: auth
  href: https://artifacts.apis.io/corsha/security/corsha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corsha-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corsha.com
- group: company
  title: ''
  type: Blog
  url: https://corsha.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corsha.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corsha.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/corsha/terms/corsha-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corsha-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corsha/privacy/corsha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corsha-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corsha/eligibility/corsha-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corsha-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/corsha/data-license/corsha-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corsha-data-license.yml
coverage:
  checked: '2026-10-11'
  detail: Docs at https://docs.corsha.com/ redirect to a JS challenge page for the OpenAPI spec, preventing machine-readable retrieval.
  evidence:
  - status: 200
    url: https://docs.corsha.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-11'
description: Corsha provides an Industrial Identity Security Platform that secures machine-to-machine connections in operational technology environments. It offers zero‑trust micro‑segmentation, continuous authentication, and real‑time threat detection for OT networks, helping enterprises modernize safely while maintaining compliance and visibility across factories, plants, and critical infrastructure.
layout: provider
modified: '2026-10-11'
name: Corsha
nav: Providers
network: true
overview: 'Corsha is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Industrial, Identity, and OT.


  Corsha''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.81
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corsha/corsha-2026-11-03T125354.png
security:
- kind: domain-security
  name: Corsha Domain Security
  slug: corsha-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: corsha
tags:
- Company
- Security
- Industrial
- Identity
- OT
website: https://corsha.com
---
