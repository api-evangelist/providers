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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/mednet/hosts/mednet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mednet-hosts.yml
- group: other
  href: https://artifacts.apis.io/mednet/vendors/mednet-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mednet-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.themednet.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.themednet.org/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://blog.themednet.org/
- group: auth
  href: https://artifacts.apis.io/mednet/security/mednet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mednet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.themednet.org
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://themednet.org/mcp
  - status: 200
    url: https://www.themednet.org
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Mednet provides a platform where physicians can share clinical insights and answers from expert physicians, aiming to fill gaps left by guidelines. Founded after the founder’s personal experience with cancer, Mednet connects doctors to a community of specialists, offering real‑world knowledge and support for patient care. The service includes tools for clinical trial search funded by the National Cancer Institute and fosters collaborative knowledge sharing among medical professionals.
image: https://www.themednet.org/opengraph-image.png
layout: provider
modified: '2026-12-21'
name: Mednet
nav: Providers
network: true
overview: 'Mednet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Clinical Decision Support, Physician Community, Medical Education, and Clinical Trials.


  Mednet''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 7.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mednet Domain Security
  slug: mednet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mednet
tags:
- Clinical Decision Support
- Physician Community
- Medical Education
- Clinical Trials
website: https://www.themednet.org
---
