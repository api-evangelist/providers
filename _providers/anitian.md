---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The HTTP API behind the Anitian SecureCloud and FedFlex console at securecloud.anitian.com. Anitian documents (in its FedRAMP 20x pilot README) that "an API is available for auditors to download evide
  name: Anitian SecureCloud / FedFlex Platform API
  slug: securecloud-platform
- description: 'An AWS API Gateway WebSocket API fronting the FedFlex agentic-AI copilot. Every plain HTTP request to copilot.anitian.com returns HTTP 426 Upgrade Required with a Sec-WebSocket-Version: 13 header; a W'
  name: Anitian FedFlex Copilot WebSocket API
  slug: fedflex-copilot
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/anitian/security/anitian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anitian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.anitian.com/
- group: company
  title: ''
  type: About
  url: https://www.anitian.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.anitian.com/all-posts/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.anitian.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.anitian.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://securecloud.anitian.com/auth/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/marketplace/seller-profile?id=31e28297-b7d4-416f-b454-59f1d0aa8865
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anitian.com/marketplace-eula/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anitian.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anitianinc
- group: company
  title: ''
  type: Partners
  url: https://www.anitian.com/partner-program/
- group: other
  title: ''
  type: CaseStudies
  url: https://www.anitian.com/resources/case-studies/
- group: design
  href: https://artifacts.apis.io/anitian/conformance/anitian-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anitian-conformance.yml
- group: auth
  href: https://artifacts.apis.io/anitian/conformance/anitian-conformance.yml
  title: ''
  type: Compliance
  url: conformance/anitian-conformance.yml
- group: auth
  href: https://artifacts.apis.io/anitian/authentication/anitian-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anitian-authentication.yml
- group: agent
  href: https://artifacts.apis.io/anitian/llms/anitian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anitian-llms.txt
- group: commercial
  href: https://artifacts.apis.io/anitian/terms/anitian-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anitian-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anitian/privacy/anitian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anitian-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anitian/eligibility/anitian-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anitian-eligibility.yml
coverage:
  checked: '2026-08-06'
  detail: Anitian's own FedRAMP 20x README says an API exists for auditors to download evidence, but the SecureCloud/FedFlex console at securecloud.anitian.com answers HTTP 307 to /auth/signin for every path including /openapi.json and /api-docs — only /api/health and the NextAuth /api/auth/* endpoints respond anonymously — and the FedFlex copilot API at copilot.anitian.com is a WebSocket-only AWS API Gateway whose $connect route returns 401, so no contract is reachable without a tenant or auditor account.
  evidence:
  - status: 307
    url: https://securecloud.anitian.com/openapi.json
  - status: 307
    url: https://securecloud.anitian.com/api-docs
  - status: 200
    url: https://securecloud.anitian.com/api/health
  - status: 426
    url: https://copilot.anitian.com/
  - status: 404
    url: https://www.anitian.com/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-08-06'
description: Anitian, Inc. is a Portland, Oregon cloud security and compliance automation company that helps SaaS providers reach and maintain U.S. federal compliance. Its FedFlex platform automates the FedRAMP lifecycle — pre-engineered AWS and Azure landing zones, AI-driven evidence collection mapped to FedRAMP 20x Key Security Indicators (KSIs) and NIST 800-53 controls, SSP generation, an auditor view for 3PAOs, and continuous monitoring — sold as FedFlex Starter (FedRAMP Low via the sponsorless 20x pilot) and FedFlex Comprehensive (Moderate/High). Anitian also sells SecureCloud compliance automation for ISO 27001, CMMC and commercial frameworks, plus managed SecOps. The company published a machine-readable FedRAMP 20x Phase One pilot package — a KSI-aligned assessment file, its data schema, and a signed 3PAO attestation from A-LIGN — publicly on GitHub. Anitian merged with Arkenstone Defense in April 2026 and now operates as "Anitian, powered by Arkenstone".
image: https://www.anitian.com/wp-content/uploads/2023/08/Anitian-blue-logo.svg
layout: provider
modified: '2026-08-06'
name: Anitian
nav: Providers
network: true
overview: 'Anitian is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Compliance, Cloud, and Governance.


  Anitian''s developer surface includes engineering blog, support, signup flow, pricing, authentication, and 15 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.61
      facet: regulatory
      mean: 13.3
      score: 30.7
      weight: 0.15
    base: 23.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.04
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 47.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 26.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: cmmc
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anitian/anitian-2026-08-07T161415.png
security:
- kind: authentication
  name: Anitian Authentication
  slug: anitian-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Anitian Domain Security
  slug: anitian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anitian
tags:
- Company
- Security
- Compliance
- Cloud
- Governance
- FedRAMP
- Government
- Risk Management
- Audit
- Automation
website: https://www.anitian.com/
---
