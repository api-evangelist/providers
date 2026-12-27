---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/postal/plans/postal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postal-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.usepostal.com/compliance
- group: design
  href: https://artifacts.apis.io/postal/conformance/postal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postal/llms/postal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postal-llms.txt
- group: other
  href: https://artifacts.apis.io/postal/hosts/postal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/postal-hosts.yml
- group: other
  href: https://artifacts.apis.io/postal/vendors/postal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/postal-vendors.yml
- group: auth
  href: https://artifacts.apis.io/postal/security/postal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/postal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/postal/security/postal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usepostal.com/
- group: company
  title: ''
  type: Blog
  url: https://www.usepostal.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.usepostal.com/get-started
- group: start
  title: ''
  type: Login
  url: https://platform.usepostal.com/auth/sign_in
- group: start
  title: ''
  type: SignUp
  url: https://platform.usepostal.com/auth/register?referralCode=POSTAL6
- group: commercial
  title: ''
  type: Pricing
  url: https://www.usepostal.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usepostal.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usepostal.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/use-postal/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.usepostal.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: usepostal.com is a Webflow marketing site for a virtual-mailbox service whose sitemap, llms.txt and footer name no API, docs or developer page; platform.usepostal.com is only the customer login app and api.usepostal.com does not resolve.
  evidence:
  - status: 200
    url: https://www.usepostal.com/sitemap.xml
  - status: 200
    url: https://www.usepostal.com/llms.txt
  - status: 200
    url: https://platform.usepostal.com/
  - status: 404
    url: https://www.usepostal.com/integrations
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Postal (usepostal.com) is a Y Combinator-backed company offering an AI-powered virtual mailbox and permanent business address: it receives and scans a business''s physical mail at secure facilities, uses AI to summarize mail and surface required actions and due dates, and pairs that with registered agent service, electronic check deposit and a compliance team that handles compliance requests. Postal publishes no public developer API; its platform is a customer web app.'
image: https://cdn.prod.website-files.com/68b848a03f7ef905bc240fe3/68b848a03f7ef905bc24104c_webclip.jpg
layout: provider
modified: '2026-12-23'
name: Postal
nav: Providers
network: true
overview: 'Postal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Mailbox, Business Address, Registered Agent, and Compliance.


  Postal''s developer surface includes engineering blog, getting-started guide, signup flow, pricing, and 14 more developer resources.'
plans:
- name: Postal Plans Pricing
  plan_count: 3
  slug: postal-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 15.1
      score: 21.0
      weight: 0.15
    base: 25.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.31
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Postal Domain Security
  slug: postal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Postal Trust Center
  slug: postal-trust-center
  summary_line: SOC 2, HIPAA
slug: postal
tags:
- Company
- Virtual Mailbox
- Business Address
- Registered Agent
- Compliance
- Mail Management
- Artificial Intelligence
website: https://www.usepostal.com/
---
