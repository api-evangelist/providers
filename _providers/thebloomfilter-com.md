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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/thebloomfilter-com/well-known/thebloomfilter-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thebloomfilter-com-status-security.txt
- group: auth
  href: https://artifacts.apis.io/thebloomfilter-com/well-known/thebloomfilter-com-bloomfilter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thebloomfilter-com-bloomfilter-security.txt
- group: agent
  href: https://artifacts.apis.io/thebloomfilter-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/thebloomfilter-com/llms/thebloomfilter-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thebloomfilter-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/thebloomfilter-com/well-known/thebloomfilter-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thebloomfilter-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thebloomfilter-com/hosts/thebloomfilter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thebloomfilter-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thebloomfilter-com/vendors/thebloomfilter-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thebloomfilter-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bloomfilter.ai/legal/terms-and-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bloomfilter.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bloomfilter.ai/legal/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/thebloomfilter-com/security/thebloomfilter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thebloomfilter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thebloomfilter.com/
- group: company
  title: ''
  type: About
  url: https://bloomfilter.ai/about/
- group: operate
  title: ''
  type: Contact
  url: https://bloomfilter.ai/contact/
- group: start
  title: ''
  type: GettingStarted
  url: https://bloomfilter.ai/how-it-works/
- group: other
  title: ''
  type: UseCases
  url: https://bloomfilter.ai/use-cases/
- group: company
  title: ''
  type: Blog
  url: https://bloomfilter.ai/writing/
- group: commercial
  href: https://artifacts.apis.io/thebloomfilter-com/terms/thebloomfilter-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thebloomfilter-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thebloomfilter-com/privacy/thebloomfilter-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thebloomfilter-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thebloomfilter-com/eligibility/thebloomfilter-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thebloomfilter-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/thebloomfilter-com/data-license/thebloomfilter-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thebloomfilter-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on any discovered host, and no documentation host providing API details was identified.
  evidence:
  - status: 404
    url: https://bloomfilter.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Bloomfilter provides a context layer that connects frontier AI models to enterprise workflow systems, enabling organizations to measure, scale, and optimize the value of AI agents. The platform focuses on process intelligence, governance, and regulated software, offering tools for model integration, value tracking, and compliance with standards such as IEC 62304 and DO-178C. Backed by Techstars, Bloomfilter aims to bring frontier efficiency to enterprises across industries.
image: https://bloomfilter.ai/og-default.png
layout: provider
modified: '2026-10-29'
name: Bloomfilter
nav: Providers
network: true
overview: 'Bloomfilter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Enterprise, Workflows, Process Intelligence, and Context Layer.


  Bloomfilter''s developer surface includes getting-started guide, engineering blog, and 19 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.55
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thebloomfilter-com/thebloomfilter-com-2026-11-03T144609.png
security:
- kind: domain-security
  name: Bloomfilter Domain Security
  slug: thebloomfilter-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thebloomfilter-com
tags:
- Artificial Intelligence
- Enterprise
- Workflows
- Process Intelligence
- Context Layer
website: https://thebloomfilter.com/
---
