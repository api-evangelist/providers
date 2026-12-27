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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.readily.ai/
- group: auth
  href: https://artifacts.apis.io/readily/security/readily-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/readily-trust-center.yml
- group: design
  href: https://artifacts.apis.io/readily/conformance/readily-conformance.yml
  title: ''
  type: Conformance
  url: conformance/readily-conformance.yml
- group: agent
  href: https://artifacts.apis.io/readily/llms/readily-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/readily-llms.txt
- group: auth
  href: https://artifacts.apis.io/readily/well-known/readily-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/readily-help-security.txt
- group: agent
  href: https://artifacts.apis.io/readily/well-known/readily-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/readily-well-known.yml
- group: other
  href: https://artifacts.apis.io/readily/hosts/readily-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/readily-hosts.yml
- group: other
  href: https://artifacts.apis.io/readily/vendors/readily-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/readily-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.readily.ai/
- group: auth
  href: https://artifacts.apis.io/readily/security/readily-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/readily-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://readily.ai
- group: company
  title: ''
  type: About
  url: https://www.readily.ai/about
- group: operate
  title: ''
  type: Support
  url: https://help.readily.ai/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.readily.ai/en/collections/19170998-getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.readily.ai/en/collections/19672362-product-release
- group: company
  title: ''
  type: Blog
  url: https://www.readily.ai/resources?type=blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.readily.ai/newsroom
- group: start
  title: ''
  type: Login
  url: https://app.readily.co/
- group: operate
  title: ''
  type: Contact
  url: https://www.readily.ai/demo/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.termly.io/policy-viewer/policy.html?policyUUID=eb1b1dc3-aace-4208-a040-45561a3ab482
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/92577707
coverage:
  checked: '2026-12-23'
  detail: Readily's site (sitemap, llms.txt, Intercom help center at help.readily.ai) documents only its hosted compliance web app and names no API, SDK, developer docs or integration surface; api.readily.ai answers its root with a JSON 404 and is undocumented.
  evidence:
  - status: 200
    url: https://www.readily.ai/llms.txt
  - status: 200
    url: https://www.readily.ai/sitemap-0.xml
  - status: 200
    url: https://help.readily.ai/en/
  - status: 404
    url: https://api.readily.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Readily is an AI-native compliance platform built for healthcare. It connects regulatory requirements with policies, contracts, assigned tasks, audits and supporting evidence for health plans, state agencies, IPAs and MSOs across Medicaid, Medicare Advantage, D-SNP and commercial lines of business, covering regulatory change management, policy management, audit review, delegation oversight and compliance search. Backed by Y Combinator and Define Ventures. Readily publishes no public API; its surface is the hosted web application and a help center.
image: https://www.readily.ai/og-image-v2.jpg
layout: provider
modified: '2026-12-23'
name: Readily
nav: Providers
network: true
overview: 'Readily is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Compliance, Regulatory Compliance, and Artificial Intelligence.


  Readily''s developer surface includes documentation, support, getting-started guide, changelog, engineering blog, and 16 more developer resources.'
plans:
- name: Readily Plans Pricing
  plan_count: 0
  slug: readily-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Readily Rate Limits
  slug: readily-rate-limits
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 12.1
      score: 16.6
      weight: 0.15
    base: 24.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 23.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Readily Domain Security
  slug: readily-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Readily Trust Center
  slug: readily-trust-center
  summary_line: SOC 2 Type 2, ISO 42001, HIPAA
slug: readily
tags:
- Company
- Healthcare
- Compliance
- Regulatory Compliance
- Artificial Intelligence
- Policy Management
- Audit
- Health Plans
website: https://readily.ai
---
