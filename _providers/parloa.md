---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Parloa Agent Management Platform (AMP) is the primary product surface for designing, testing, scaling, optimizing, and securing AI voice and chat agents for contact centers. AMP supports custom RE
  name: Parloa Agent Management Platform (AMP)
  slug: parloa-agent-management-platform
- description: 'Parloa AMP can be extended with custom services exposed over REST that the AI agent calls during a conversation to retrieve customer data from CRM systems, look up orders, verify identity, or trigger '
  name: Parloa Custom REST Services Integration
  slug: parloa-custom-rest-services
- description: Parloa API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-11); not the provider's own document.
  name: Parloa API
  slug: parloa-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/parloa/rules/parloa-rules.yml
  title: ''
  type: Spectral
  url: rules/parloa-rules.yml
- group: design
  href: https://artifacts.apis.io/parloa/vocabulary/parloa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parloa-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/parloa/conformance/parloa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parloa-conformance.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parloa
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parloa.com/terms-policies/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.parloa.com/
- group: agent
  href: https://artifacts.apis.io/parloa/llms/parloa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parloa-llms.txt
- group: agent
  href: https://artifacts.apis.io/parloa/well-known/parloa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parloa-well-known.yml
- group: other
  href: https://artifacts.apis.io/parloa/hosts/parloa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parloa-hosts.yml
- group: build
  href: https://artifacts.apis.io/parloa/integrations/parloa-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/parloa-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/parloa/vendors/parloa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parloa-vendors.yml
- group: build
  href: https://artifacts.apis.io/parloa/packages/parloa-packages.yml
  title: ''
  type: SDKs
  url: packages/parloa-packages.yml
- group: build
  href: https://artifacts.apis.io/parloa/packages/parloa-packages.yml
  title: ''
  type: Packages
  url: packages/parloa-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.parloa.com/access/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.parloa.com/platform/pricing/
- group: commercial
  href: https://artifacts.apis.io/parloa/plans/parloa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parloa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parloa/rate-limits/parloa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parloa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parloa/finops/parloa-finops.yml
  title: ''
  type: FinOps
  url: finops/parloa-finops.yml
- group: auth
  href: https://artifacts.apis.io/parloa/security/parloa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/parloa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/parloa/security/parloa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parloa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.parloa.com/
- group: other
  title: ''
  type: Developer
  url: https://docs.amp.parloa.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parloa.com/
- group: company
  title: ''
  type: Blog
  url: https://www.parloa.com/resources/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.amp.parloa.com/getting-started/release-notes
- group: build
  title: ''
  type: Integrations
  url: https://www.parloa.com/platform/integrations/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parloa.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parloa/
- group: operate
  title: ''
  type: Support
  url: https://www.parloa.com/contact/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.parloa.com/llms.txt
- group: other
  href: https://artifacts.apis.io/parloa/privacy/parloa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parloa-privacy-policy.yml
coverage:
  checked: '2026-12-10'
  detail: MCP endpoint https://api.parloa.com/mcp returns 401 Unauthorized, indicating API access requires authentication.
  evidence:
  - status: 401
    url: https://api.parloa.com/mcp
  reason: auth-required
  state: gated
created: '2026-05-23'
description: Parloa is the AI agent management platform for enterprise customer experience, enabling voice and chat AI agents that automate and personalize interactions across financial services, utilities, eCommerce, healthcare, media, and IT. The platform supports designing, testing, scaling, optimizing, and securing agents, integrates with CCaaS, telephony, CRM, and ERP systems, and offers REST APIs and integration tooling through customer and partner accounts.
finops:
- has_sources: false
  method: generated
  name: Parloa Finops
  primary_unit: ''
  service_category: API
  slug: parloa-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parloa.png
layout: provider
modified: '2026-05-23'
name: Parloa
nav: Providers
network: true
overview: 'Parloa is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agents, Artificial Intelligence, Call Center, CCaaS, and Contact Center.


  The Parloa catalog on APIs.io includes 1 Spectral governance ruleset.


  Parloa''s developer surface includes pricing, documentation, engineering blog, changelog, support, and 26 more developer resources.'
plans:
- name: Parloa Plans Pricing
  plan_count: 1
  slug: parloa-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Parloa Rate Limits
  slug: parloa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Parloa API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: parloa-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 17.9
      score: 17.2
      weight: 0.15
    base: 27.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.88
  coverage:
    artifact_dirs: 21
    catalog_earned: 44.8
    catalog_earned_first_party: 0.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 23.3
    discoverability: 69.6
    operational_transparency: 23.8
  previous_composite: 27.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parloa/parloa-2026-06-20T191418.png
security:
- kind: domain-security
  name: Parloa Domain Security
  slug: parloa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Parloa Trust Center
  slug: parloa-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: parloa
tags:
- Agents
- Artificial Intelligence
- Call Center
- CCaaS
- Contact Center
- Conversational AI
- Customer Experience
- Generative AI
- Telephony
- Voice
website: https://www.parloa.com/
---
