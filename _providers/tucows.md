---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Wholesale reseller API for domain-name lookup, registration, transfer, renewal, DNS-zone management and TLS/SSL certificate ordering. An XML-over-HTTPS POST protocol authenticated with a reseller user
  name: OpenSRS Domains and TLS/SSL API
  slug: opensrs-domains-and-tlsssl-api
- description: The OpenSRS Mail API is the provisioning interface for the OpenSRS hosted email system — create, modify and delete mailboxes, aliases, domains and other aspects of the service. A stateless web service
  name: OpenSRS Email API (OMA)
  slug: opensrs-email-api-oma
artifact_total: 8
asyncapis:
- description: ''
  name: Tucows Opensrs Domains Events
  slug: tucows-opensrs-domains-events
common:
- group: company
  title: ''
  type: Blog
  url: https://tucows.com/investors/news
- group: company
  title: ''
  type: Website
  url: https://tucows.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://opensrs.com
- group: docs
  title: ''
  type: Documentation
  url: https://domains.opensrs.guide
- group: docs
  title: ''
  type: APIReference
  url: https://domains.opensrs.guide/docs/quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://domains.opensrs.guide/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://support.opensrs.com/support/home
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tucows
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opensrs.com
- group: commercial
  title: ''
  type: Pricing
  url: https://opensrs.com/domains/pricing/
- group: start
  title: ''
  type: Login
  url: https://manage.opensrs.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opensrs.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opensrs.com/payment-terms/
- group: agent
  href: https://artifacts.apis.io/tucows/llms/tucows-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tucows-llms.txt
- group: auth
  href: https://artifacts.apis.io/tucows/authentication/tucows-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tucows-authentication.yml
- group: design
  href: https://artifacts.apis.io/tucows/errors/tucows-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tucows-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tucows/conventions/tucows-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tucows-conventions.yml
- group: design
  href: https://artifacts.apis.io/tucows/lifecycle/tucows-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tucows-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tucows/lifecycle/tucows-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tucows-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/tucows/sandbox/tucows-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tucows-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/tucows/mcp/tucows-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tucows-mcp.yml
- group: design
  href: https://artifacts.apis.io/tucows/asyncapi/tucows-opensrs-domains-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/tucows-opensrs-domains-events.yml
- group: design
  href: https://artifacts.apis.io/tucows/conformance/tucows-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tucows-conformance.yml
- group: design
  href: https://artifacts.apis.io/tucows/data-model/tucows-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tucows-data-model.yml
- group: agent
  href: https://artifacts.apis.io/tucows/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/tucows/security/tucows-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tucows-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tucows/terms/tucows-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tucows-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tucows/privacy/tucows-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tucows-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tucows/eligibility/tucows-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tucows-eligibility.yml
created: '2026-07-17'
description: Tucows is one of the world's largest internet-services and domain companies. Its OpenSRS division runs a wholesale reseller platform for domain-name registration, DNS, TLS/SSL certificates and hosted email, exposed through the OpenSRS API (an XML-over-HTTPS reseller protocol) and the OpenSRS Mail API (OMA). Tucows also operates Wavelo, a telecom BSS/OSS billing, provisioning and subscriber-management platform for communication service providers, and the Ting Internet fiber business. This profile captures the public OpenSRS developer surface — the domains/SSL API, the email provisioning API, authentication, error codes, sandbox, events and lifecycle. Tucows is a Union Square Ventures portfolio company.
image: https://files.readme.io/fd0f1b4-small-OpenSRS_knowledgebase_1.png
layout: provider
modified: '2026-10-06'
name: Tucows
nav: Providers
network: true
overview: 'Tucows is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Domains, DNS, and SSL.


  The Tucows catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Tucows'' developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, authentication, and 22 more developer resources.'
random_paper: 37
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    base: 43.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.62
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 42.6
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tucows/tucows-2026-08-17T082459.png
security:
- kind: authentication
  name: Tucows Authentication
  slug: tucows-authentication
  summary_line: apiKey/signature · 2 schemes
- kind: domain-security
  name: Tucows Domain Security
  slug: tucows-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Order an SSL/TLS certificate
  slug: tucows-order-ssl-certificate
  url: https://artifacts.apis.io/tucows/skills/tucows-order-ssl-certificate.md
- name: Register a domain with OpenSRS
  slug: tucows-register-a-domain
  url: https://artifacts.apis.io/tucows/skills/tucows-register-a-domain.md
- name: Find expiring domains and renew them
  slug: tucows-renew-and-manage-domains
  url: https://artifacts.apis.io/tucows/skills/tucows-renew-and-manage-domains.md
slug: tucows
tags:
- Company
- Infrastructure
- Domains
- DNS
- SSL
- Email
- Registrar
- Telecommunications
website: https://tucows.com
---
