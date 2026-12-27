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
- description: Provides access to the Exit Cleanly guides and tools documentation. No machine‑readable contract was found; the API surface is described in HTML guides.
  name: Exit Cleanly API
  slug: exit-cleanly-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/exitcleanly-com/security/exitcleanly-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/exitcleanly-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/exitcleanly-com/llms/exitcleanly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exitcleanly-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/exitcleanly-com/well-known/exitcleanly-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exitcleanly-com-security.txt
- group: agent
  href: https://artifacts.apis.io/exitcleanly-com/well-known/exitcleanly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exitcleanly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/exitcleanly-com/hosts/exitcleanly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exitcleanly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/exitcleanly-com/vendors/exitcleanly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exitcleanly-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/exitcleanly-com/security/exitcleanly-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/exitcleanly-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/exitcleanly-com/security/exitcleanly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exitcleanly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exitcleanly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://exitcleanly.com/guides/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exitcleanly.com/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://exitcleanly.com/contact/
coverage:
  checked: '2026-11-07'
  detail: Documentation is served as HTML pages rendered by JavaScript, with no machine‑readable OpenAPI or other contract available.
  evidence:
  - status: 200
    url: https://exitcleanly.com/guides/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: ExitCleanly provides free state‑by‑state guides and tools for employees facing a PIP or layoff, employers handling terminations, and business owners dissolving an LLC. The content is informational, not legal advice, and includes calculators, templates, and step‑by‑step instructions across employment and business closure topics.
image: https://exitcleanly.com/og.png
layout: provider
modified: '2026-11-07'
name: Exit Cleanly
nav: Providers
network: true
overview: 'Exit Cleanly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business, Employment, Legal, Guides, and Tools.


  Exit Cleanly''s developer surface includes documentation and 11 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 18.8
      score: 17.0
      weight: 0.15
    base: 12.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.02
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Exit Cleanly Domain Security
  slug: exitcleanly-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Exit Cleanly Vulnerability Disclosure
  slug: exitcleanly-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: exitcleanly-com
tags:
- Business
- Employment
- Legal
- Guides
- Tools
website: https://exitcleanly.com/
---
