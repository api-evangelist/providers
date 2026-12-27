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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/groundcontrol/vendors/groundcontrol-vendors.yml
  title: ''
  type: Vendors
  url: vendors/groundcontrol-vendors.yml
- group: design
  href: https://artifacts.apis.io/groundcontrol/conformance/groundcontrol-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groundcontrol-conformance.yml
- group: agent
  href: https://artifacts.apis.io/groundcontrol/llms/groundcontrol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groundcontrol-llms.txt
- group: agent
  href: https://artifacts.apis.io/groundcontrol/llms/groundcontrol-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groundcontrol-docs-llms.txt
- group: auth
  href: https://artifacts.apis.io/groundcontrol/well-known/groundcontrol-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/groundcontrol-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/groundcontrol/well-known/groundcontrol-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groundcontrol-well-known.yml
- group: other
  href: https://artifacts.apis.io/groundcontrol/hosts/groundcontrol-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groundcontrol-hosts.yml
- group: build
  href: https://artifacts.apis.io/groundcontrol/integrations/groundcontrol-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/groundcontrol-integration-edges.yml
- group: start
  title: ''
  type: Login
  url: https://app.us-gov.gndctl.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gndctl.com/en/articles/9899697-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gndctl.com/
- group: auth
  href: https://artifacts.apis.io/groundcontrol/security/groundcontrol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groundcontrol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gndctl.com/
- group: company
  title: ''
  type: Blog
  url: https://gndctl.com/resources/
- group: company
  title: ''
  type: AboutUs
  url: https://gndctl.com/about-us/
- group: auth
  title: ''
  type: BugBounty
  url: https://gndctl.com/bug-bounty/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gndctl.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gndctl.com/terms
- group: company
  title: ''
  type: Careers
  url: https://ats.rippling.com/groundcontrol/jobs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/groundcontrol-software
- group: operate
  title: ''
  type: Support
  url: mailto:support@gndctl.com
created: '2026-12-16'
description: GroundControl (doing business as GNDCTL) is a Y Combinator-backed quality software company for aerospace, defense and advanced manufacturing. Its platform helps contract manufacturers and suppliers create AS9102 first article inspection (FAI) reports and PPAP packages, review supplier submissions with Insights, check incoming purchase orders against quotes with PO Review, and run CMMC-oriented visitor check-in, reducing manual paperwork and submission rejections.
image: https://gndctl.com/images/website-files/site-preview-og.png
layout: provider
modified: '2026-12-16'
name: GroundControl
nav: Providers
network: true
overview: 'GroundControl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Aerospace, Quality Management, and First Article Inspection.


  GroundControl''s developer surface includes getting-started guide, documentation, engineering blog, support, and 17 more developer resources.'
plans:
- name: GroundControl Plans Pricing
  plan_count: 0
  slug: groundcontrol-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    base: 21.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.4
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GroundControl Domain Security
  slug: groundcontrol-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: groundcontrol
tags:
- Company
- Manufacturing
- Aerospace
- Quality Management
- First Article Inspection
- AS9102
- PPAP
- Supplier Quality
- CMMC
website: https://gndctl.com/
---
