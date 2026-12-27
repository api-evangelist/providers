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
  href: https://artifacts.apis.io/radiobotics/well-known/radiobotics-product-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/radiobotics-product-security.txt
- group: agent
  href: https://artifacts.apis.io/radiobotics/well-known/radiobotics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/radiobotics-well-known.yml
- group: other
  href: https://artifacts.apis.io/radiobotics/hosts/radiobotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/radiobotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/radiobotics/vendors/radiobotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/radiobotics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://radiobotics.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://radiobotics.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://radiobotics.com/news-events/news/
- group: company
  title: ''
  type: Blog
  url: https://radiobotics.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/radiobotics
- group: auth
  href: https://artifacts.apis.io/radiobotics/security/radiobotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radiobotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://radiobotics.com
coverage:
  checked: '2026-12-20'
  detail: The provider’s website returns HTML for /openapi.json instead of a machine‑readable OpenAPI document.
  evidence:
  - status: 200
    url: https://radiobotics.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Radiobotics provides expert-level artificial intelligence support for trauma X‑ray imaging, offering advanced diagnostic assistance to radiologists and medical professionals. The platform leverages deep learning to analyze X‑ray images, detect anomalies, and improve diagnostic accuracy, aiming to enhance patient outcomes and streamline radiology workflows.
image: https://radiobotics.com/wp-content/uploads/2026/11/Radiobotics-new-featured-image.webp
layout: provider
modified: '2026-12-20'
name: Radiobotics
nav: Providers
network: true
overview: 'Radiobotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Medical Imaging, Radiology, Healthcare, and Diagnostics.


  Radiobotics'' developer surface includes engineering blog and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 11.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Radiobotics Domain Security
  slug: radiobotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: radiobotics
tags:
- Artificial Intelligence
- Medical Imaging
- Radiology
- Healthcare
- Diagnostics
website: https://radiobotics.com
---
