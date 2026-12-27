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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/kit-project-com/security/kit-project-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kit-project-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/kit-project-com/llms/kit-project-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kit-project-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/kit-project-com/well-known/kit-project-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kit-project-com-security.txt
- group: agent
  href: https://artifacts.apis.io/kit-project-com/well-known/kit-project-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kit-project-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kit-project-com/hosts/kit-project-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kit-project-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kit-project-com/vendors/kit-project-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kit-project-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kit-project-com/security/kit-project-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kit-project-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kit-project-com/security/kit-project-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kit-project-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kit-project.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://kit-project.com/install/
- group: company
  title: ''
  type: Blog
  url: https://kit-project.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kit-project.com/terms/
coverage:
  checked: '2026-11-13'
  detail: The provider's website offers no machine‑readable API specifications despite public pages.
  evidence:
  - status: 200
    url: https://kit-project.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kit provides a private, local AI memory assistant that runs on your Mac or company servers, allowing you to store, retrieve, and manage AI‑generated context securely. It offers beta software for individuals and enterprises, integrates with popular AI tools, and emphasizes data ownership and privacy.
image: https://kit-project.com/assets/img/og-home.jpg
layout: provider
modified: '2026-11-13'
name: Kit
nav: Providers
network: true
overview: 'Kit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Privacy, Beta, and Collaboration.


  Kit''s developer surface includes getting-started guide, engineering blog, and 10 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 12.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kit-project-com/kit-project-com-2026-12-08T222907.png
security:
- kind: domain-security
  name: Kit Domain Security
  slug: kit-project-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kit Vulnerability Disclosure
  slug: kit-project-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kit-project-com
tags:
- Artificial Intelligence
- Memory
- Privacy
- Beta
- Collaboration
website: https://kit-project.com/
---
