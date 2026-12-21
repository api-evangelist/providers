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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/monterismedical/hosts/monterismedical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/monterismedical-hosts.yml
- group: other
  href: https://artifacts.apis.io/monterismedical/vendors/monterismedical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/monterismedical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/monterismedical/security/monterismedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monterismedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.monteris.com
coverage:
  checked: '2026-12-19'
  detail: No public API documentation or OpenAPI spec found on provider hosts (api.monteris.com returned no response).
  evidence:
  - status: no-response
    url: https://api.monteris.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Monterismedical is a healthcare technology company that provides digital solutions for medical device management and patient data integration. The company focuses on building platforms that enable clinicians and administrators to monitor device performance, ensure regulatory compliance, and improve patient outcomes through data-driven insights. While detailed public information is limited, Monterismedical appears to operate within the medical device and health IT sector, offering services that bridge the gap between hardware manufacturers and healthcare providers.
layout: provider
modified: '2026-12-16'
name: Monterismedical
nav: Providers
network: true
overview: Monterismedical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 0
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.73
  coverage:
    artifact_dirs: 4
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Monterismedical Domain Security
  slug: monterismedical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: monterismedical
tags:
- Company
website: https://www.monteris.com
---
