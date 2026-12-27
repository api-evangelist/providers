---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to GovInbox data and functionality as described in the Connect documentation.
  name: GovInbox API
  slug: govinbox-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/getgovinbox-com/plans/getgovinbox-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getgovinbox-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getgovinbox-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://getgovinbox.com/contact
- group: agent
  href: https://artifacts.apis.io/getgovinbox-com/llms/getgovinbox-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getgovinbox-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/getgovinbox-com/well-known/getgovinbox-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getgovinbox-com-security.txt
- group: agent
  href: https://artifacts.apis.io/getgovinbox-com/well-known/getgovinbox-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getgovinbox-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getgovinbox-com/hosts/getgovinbox-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getgovinbox-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getgovinbox-com/vendors/getgovinbox-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getgovinbox-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/getgovinbox-com/packages/getgovinbox-com-packages.yml
  title: ''
  type: SDKs
  url: packages/getgovinbox-com-packages.yml
- group: build
  href: https://artifacts.apis.io/getgovinbox-com/packages/getgovinbox-com-packages.yml
  title: ''
  type: Packages
  url: packages/getgovinbox-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/getgovinbox-com/security/getgovinbox-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getgovinbox-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getgovinbox-com/security/getgovinbox-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getgovinbox-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getgovinbox.com/
- group: company
  title: ''
  type: Blog
  url: https://getgovinbox.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://getgovinbox.com/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://getgovinbox.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getgovinbox.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getgovinbox.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@getgovinbox.com
coverage:
  checked: '2026-11-10'
  detail: The provider's documentation pages are HTML rendered with JavaScript and no machine‑readable OpenAPI or other contract was found.
  evidence:
  - status: 200
    url: https://getgovinbox.com/connect
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: GovInbox provides daily monitoring of U.S. federal contract opportunities and grant postings, delivering plain‑English briefs and on‑demand search of award history and recompetes. It checks SAM.gov every four hours, filters set‑aside notices, and offers AI‑ready summaries for contractors and their agents.
image: https://getgovinbox.com/og.png
layout: provider
modified: '2026-11-09'
name: GovInbox
nav: Providers
network: true
overview: 'GovInbox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Contracting, Software-as-a-Service, Artificial Intelligence, and Data.


  GovInbox''s developer surface includes engineering blog, documentation, pricing, support, and 15 more developer resources.'
plans:
- name: GovInbox Plans Pricing
  plan_count: 4
  slug: getgovinbox-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 13.3
      score: 25.5
      weight: 0.15
    base: 23.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.82
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getgovinbox-com/getgovinbox-com-2026-12-08T212115.png
security:
- kind: domain-security
  name: GovInbox Domain Security
  slug: getgovinbox-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GovInbox Vulnerability Disclosure
  slug: getgovinbox-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getgovinbox-com
tags:
- Government
- Contracting
- Software-as-a-Service
- Artificial Intelligence
- Data
website: https://getgovinbox.com/
---
