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
- group: auth
  href: https://artifacts.apis.io/savana/security/savana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/savana-domain-security.yml
- group: design
  href: https://artifacts.apis.io/savana/conformance/savana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/savana-conformance.yml
- group: design
  href: https://artifacts.apis.io/savana/lifecycle/savana-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/savana-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/savana/llms/savana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/savana-llms.txt
- group: company
  title: ''
  type: Website
  url: https://savanainc.com/
- group: other
  title: ''
  type: Platform
  url: https://savanainc.com/platform/
- group: operate
  title: ''
  type: Support
  url: https://savanainc.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://savanainc.happyfox.com/
- group: company
  title: ''
  type: Blog
  url: https://savanainc.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://savanainc.com/feed/
- group: company
  title: ''
  type: News
  url: https://savanainc.com/company/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/savanainc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://savanainc.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://savanainc.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://savanainc.com/company/
- group: company
  title: ''
  type: Careers
  url: https://savanainc.com/company/careers/
- group: operate
  title: ''
  type: ContactUs
  url: https://savanainc.com/contact/
- group: start
  title: ''
  type: Demo
  url: https://savanainc.com/request-a-demo/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/savana-inc./
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCR2YGJCa2VJGIO9QpnwRAAw
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/savana_stock/
- group: other
  href: https://artifacts.apis.io/savana/privacy/savana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/savana-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/savana/compliance/savana-compliance.yml
  title: ''
  type: Attestations
  url: compliance/savana-compliance.yml
coverage:
  checked: '2026-08-05'
  detail: Savana markets "Banking APIs" as the core of its platform but publishes no developer surface at all — the 13-page Yoast sitemap ends at "Request a Demo", the api./docs./developer. subdomains do not resolve, and the only documentation host that exists (savanainc.happyfox.com) is a customer login wall.
  evidence:
  - status: 200
    url: https://savanainc.com/request-a-demo/
  - status: 404
    url: https://savanainc.com/developers
  - status: 404
    url: https://savanainc.com/openapi.json
  - status: 200
    url: https://savanainc.happyfox.com/
  - status: 301
    url: http://status.savanainc.com/
  reason: sales-gate
  state: gated
created: '2026-08-05'
description: Savana is a Malvern, Pennsylvania based financial software company, founded in 2009, that sells a cloud-native, API-first Digital Delivery Platform to banks, credit unions and fintechs. The platform sits above the core banking system rather than replacing it, unifying banker-facing experiences (CRM, BPM, servicing, assisted account opening) and customer-facing experiences (online and mobile banking, digital account opening) across any core, and shipping 140+ pre-built configurable servicing workflows. Savana markets a set of "Banking APIs" that orchestrate whole servicing processes — not just data exchange — between assisted and self-service channels, but as of this profile the company publishes no public developer portal, API reference, or machine-readable specification; documentation and the status page are reachable only by authenticated customers. Savana raised a $45M Series A led by Georgian with participation from Fiserv in 2022.
image: https://savanainc.com/wp-content/uploads/2025/07/headerlogo.png
layout: provider
modified: '2026-08-05'
name: Savana
nav: Providers
network: true
overview: 'Savana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Financial Services, Core Banking, and Digital Banking.


  Savana''s developer surface includes support, engineering blog, product news, YouTube channel, and 19 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 20.4
      score: 16.2
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.67
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 15.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/savana/savana-2026-09-02T154441.png
security:
- kind: domain-security
  name: Savana Domain Security
  slug: savana-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: savana
tags:
- Company
- Banking
- Financial Services
- Core Banking
- Digital Banking
- Credit Union
- Fintech
- Account Opening
- Workflow Automation
- CRM
- Business Process Management
- Bank Servicing
website: https://savanainc.com/
---
