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
  href: https://artifacts.apis.io/lgisolutions/hosts/lgisolutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lgisolutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/lgisolutions/vendors/lgisolutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lgisolutions-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lgisolutions.com/en/healthcare/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.lgisolutions.com/en-US/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lgisolutions.com/en/healthcare/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://lgisolutions.com/fr/sante/blogue/news/lgi-cegid-unissent-faire-progresser-innovation-sante
- group: company
  title: ''
  type: Blog
  url: https://lgisolutions.com/en/healthcare/blog
- group: auth
  href: https://artifacts.apis.io/lgisolutions/security/lgisolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lgisolutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lgisolutions.com
- group: docs
  title: ''
  type: Documentation
  url: https://lgisolutions.com/en/healthcare
coverage:
  checked: '2026-12-14'
  detail: Provider docs are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://lgisolutions.com/en/healthcare
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: LGI Solutions provides healthcare software platforms including electronic documentation, supply chain management, workforce automation, and patient care tools. Their portfolio spans LGI Electronic Documentation, LGI ContinuumCore data warehouse, LGI Automation Agent, and LGI Med‑Urge emergency response. The company serves hospitals and health networks, offering integrated solutions to streamline clinical workflows, improve data accessibility, and enhance operational efficiency across Canada and international markets.
image: https://lgisolutions.com/hubfs/LGI%20-%20main%20website%20images/LGI%20-%20home/lgi-homepage-nurse-smiling-banner.jpg
layout: provider
modified: '2026-12-14'
name: Lgisolutions
nav: Providers
network: true
overview: 'Lgisolutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Software, Platform, Automation, and Data.


  Lgisolutions'' developer surface includes support, engineering blog, documentation, and 7 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lgisolutions Domain Security
  slug: lgisolutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lgisolutions
tags:
- Healthcare
- Software
- Platform
- Automation
- Data
website: https://lgisolutions.com
---
