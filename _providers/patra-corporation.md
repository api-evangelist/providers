---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/patra-corporation/security/patra-corporation-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/patra-corporation-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/patra-corporation/conformance/patra-corporation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/patra-corporation-conformance.yml
- group: agent
  href: https://artifacts.apis.io/patra-corporation/llms/patra-corporation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/patra-corporation-llms.txt
- group: other
  href: https://artifacts.apis.io/patra-corporation/hosts/patra-corporation-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/patra-corporation-hosts.yml
- group: other
  href: https://artifacts.apis.io/patra-corporation/vendors/patra-corporation-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/patra-corporation-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/patracorp
- group: auth
  href: https://artifacts.apis.io/patra-corporation/security/patra-corporation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/patra-corporation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/patra-corporation/security/patra-corporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patra-corporation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.patracorp.com/
- group: company
  title: ''
  type: About
  url: https://www.patracorp.com/about-patra/
- group: other
  title: ''
  type: Leadership
  url: https://www.patracorp.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.patracorp.com/insights/blogs/
- group: operate
  title: ''
  type: Support
  url: https://www.patracorp.com/about-patra/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.patracorp.com/about-patra/privacy-policy/
- group: commercial
  title: ''
  type: Legal
  url: https://www.patracorp.com/about-patra/legal-and-compliance/
- group: auth
  title: ''
  type: VulnerabilityDisclosurePolicy
  url: https://www.patracorp.com/about-patra/vulnerability-disclosure-policy/
- group: company
  title: ''
  type: Careers
  url: https://patracorp.darwinbox.com/ms/candidatev2/main/careers/
coverage:
  checked: '2026-12-23'
  detail: patracorp.com (homepage and every sitemap URL) links no developer portal, API reference or spec, api./developer./docs.patracorp.com do not resolve, the patracorp GitHub org lists 0 public repos, and the contract probes of www.patracorp.com found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://www.patracorp.com/
  - status: 200
    url: https://www.patracorp.com/sitemap_index.xml
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Patra Corporation (Patra), headquartered in El Dorado Hills, California, provides an agentic AI platform and outsourced services for insurance operations. Its Insurance Intelligence Platform combines AI agents, workflow orchestration and insurance experts in the loop, with E&O accountability, to automate back-office work such as policy checking, small account management, call center, employee benefits administration and print and virtual mail for retail agencies, wholesalers, MGAs/MGUs and carriers. The company publishes no public developer portal or API documentation on its site.
image: https://www.patracorp.com/wp-content/themes/patratheme/images/logo.png
layout: provider
modified: '2026-12-23'
name: Patra Corporation
nav: Providers
network: true
overview: 'Patra Corporation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurance Operations, AI Agents, and Artificial Intelligence.


  Patra Corporation''s developer surface includes engineering blog, support, legal docs, and 14 more developer resources.'
plans:
- name: Patra Corporation Plans Pricing
  plan_count: 0
  slug: patra-corporation-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Patra Corporation Rate Limits
  slug: patra-corporation-rate-limits
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 16.6
      score: 19.2
      weight: 0.15
    base: 10.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.06
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Patra Corporation Domain Security
  slug: patra-corporation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Patra Corporation Vulnerability Disclosure
  slug: patra-corporation-vulnerability-disclosure
  summary_line: no policy recorded
slug: patra-corporation
tags:
- Company
- Insurance
- Insurance Operations
- AI Agents
- Artificial Intelligence
- Business Process Outsourcing
- Policy Checking
website: https://www.patracorp.com/
---
