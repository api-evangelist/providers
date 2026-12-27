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
  href: https://artifacts.apis.io/koop/plans/koop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/koop-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.koop.ai/compliance
- group: other
  href: https://artifacts.apis.io/koop/hosts/koop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koop-hosts.yml
- group: other
  href: https://artifacts.apis.io/koop/vendors/koop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/koop-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.koop.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.koop.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.koop.ai/plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.koop.ai/news
- group: start
  title: ''
  type: Login
  url: https://client-portal.koop.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.koop.ai/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.koop.ai/blog
- group: auth
  href: https://artifacts.apis.io/koop/security/koop-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/koop-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/koop/security/koop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.koop.ai/
coverage:
  checked: '2026-12-05'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite documentation pages being present.
  evidence:
  - status: 200
    url: https://www.koop.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Koop provides an AI‑powered compliance and risk management platform (MCP) that helps companies achieve certifications such as SOC 2, ISO 27001, CMMC, NIST 800‑171 and more. Their service includes automated evidence collection, policy templates, insurance products, and a Trust Center for publishing credentials, targeting startups, enterprises and government contractors.
image: https://cdn.prod.website-files.com/65783be66326b68e4a3c963a/659e87cf03acf6ed2d454122_image%20(1).png
layout: provider
modified: '2026-12-05'
name: Koop
nav: Providers
network: true
overview: 'Koop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Compliance, Artificial Intelligence, Risk Management, Security, and Insurance.


  Koop''s developer surface includes pricing, getting-started guide, engineering blog, and 11 more developer resources.'
plans:
- name: Koop Plans Pricing
  plan_count: 3
  slug: koop-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 16.6
      score: 13.0
      weight: 0.15
    base: 22.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koop/koop-2026-12-08T223337.png
security:
- kind: domain-security
  name: Koop Domain Security
  slug: koop-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Koop Trust Center
  slug: koop-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
slug: koop
tags:
- Compliance
- Artificial Intelligence
- Risk Management
- Security
- Insurance
website: https://www.koop.ai/
---
