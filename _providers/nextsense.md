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
- description: API for digital signature and document workflow services as described in the developer portal.
  name: NextSense API
  slug: nextsense-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/nextsense/hosts/nextsense-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nextsense-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developers.nextsense.com/privacy-policy.nspx
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.nextsense.com/getting-started-se.nspx
- group: docs
  title: ''
  type: Documentation
  url: https://developers.nextsense.com/
- group: auth
  href: https://artifacts.apis.io/nextsense/security/nextsense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextsense-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nextsense.com/
created: '2026-12-17'
description: Nextsense provides digital transformation solutions, focusing on electronic signatures, remote signing, and secure document workflows. The company offers a suite of products including Signature Activation Modules, signing servers, time‑stamp authorities, and e‑prescription services, serving sectors such as government, finance, telecom, and healthcare. Their platform enables partners and resellers to integrate advanced cryptographic services into applications, emphasizing compliance with EU trust lists and qualified signature creation devices.
image: https://www.nextsense.com/2019/09/02/About.png
layout: provider
modified: '2026-12-17'
name: NextSense
nav: Providers
network: true
overview: 'NextSense is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Transformation, E-Signature, Secure Documents, and Cloud Services.


  NextSense''s developer surface includes getting-started guide, documentation, and 4 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 11.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.3
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NextSense Domain Security
  slug: nextsense-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nextsense
tags:
- Company
- Digital Transformation
- E-Signature
- Secure Documents
- Cloud Services
website: https://www.nextsense.com/
---
