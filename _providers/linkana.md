---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/linkana/plans/linkana-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkana-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/linkana/changelog/linkana-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linkana-changelog.yml
- group: design
  href: https://artifacts.apis.io/linkana/lifecycle/linkana-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linkana-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/linkana/conformance/linkana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linkana-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linkana/llms/linkana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkana-llms.txt
- group: other
  href: https://artifacts.apis.io/linkana/hosts/linkana-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/linkana-hosts.yml
- group: build
  href: https://artifacts.apis.io/linkana/integrations/linkana-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/linkana-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/linkana/vendors/linkana-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/linkana-vendors.yml
- group: auth
  href: https://artifacts.apis.io/linkana/security/linkana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.linkana.com
- group: company
  title: ''
  type: Blog
  url: https://www.linkana.com/blog/
- group: start
  title: ''
  type: Login
  url: https://app.linkana.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linkana.com/termos-e-condicoes-de-uso/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linkana.com/politica-de-privacidade/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.linkana.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.linkana.com/
- group: operate
  title: ''
  type: Support
  url: https://www.linkana.com/contato/
- group: operate
  title: ''
  type: FAQ
  url: https://www.linkana.com/faq/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/linkana/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@LinkanaBR
- group: other
  title: ''
  type: Email
  url: mailto:contato@linkana.com
created: '2026-12-23'
description: Linkana is a Brazilian, Y Combinator-backed supplier relationship management (SRM) and supplier compliance platform. It centralizes supplier registration, onboarding and approval (homologação), continuous monitoring and governance, validating supplier data against official Brazilian sources such as Receita Federal and Sintegra, checking certificates and labor and compliance records, and integrating with ERPs and procurement suites such as SAP Ariba and Coupa. Its site describes it as the supplier SRM and compliance platform used by large Brazilian companies. No public developer API documentation was found on its site.
image: https://www.linkana.com/images/og-image.jpg
layout: provider
modified: '2026-12-23'
name: Linkana
nav: Providers
network: true
overview: 'Linkana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Supplier Management, SRM, Procurement, and Compliance.


  Linkana''s developer surface includes changelog, engineering blog, support, FAQ, YouTube channel, and 16 more developer resources.'
plans:
- name: Linkana Plans Pricing
  plan_count: 1
  slug: linkana-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Linkana Rate Limits
  slug: linkana-rate-limits
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    base: 23.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.13
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Linkana Domain Security
  slug: linkana-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: linkana
tags:
- Company
- Supplier Management
- SRM
- Procurement
- Compliance
- Supplier Onboarding
- Brazil
website: https://www.linkana.com
---
