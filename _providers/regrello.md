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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://www.regrello.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.regrello.com/
- group: design
  href: https://artifacts.apis.io/regrello/lifecycle/regrello-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/regrello-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/regrello/llms/regrello-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/regrello-llms.txt
- group: agent
  href: https://artifacts.apis.io/regrello/well-known/regrello-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/regrello-well-known.yml
- group: other
  href: https://artifacts.apis.io/regrello/hosts/regrello-hosts.yml
  title: ''
  type: Hosts
  url: hosts/regrello-hosts.yml
- group: build
  href: https://artifacts.apis.io/regrello/integrations/regrello-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/regrello-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/regrello/vendors/regrello-vendors.yml
  title: ''
  type: Vendors
  url: vendors/regrello-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.salesforce.com/news/stories/agentforce-operations-announcement/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.salesforce.com/
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: auth
  href: https://artifacts.apis.io/regrello/security/regrello-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/regrello-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/regrello/security/regrello-trust-center.yml
  title: ''
  type: Compliance
  url: security/regrello-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/regrello/security/regrello-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/regrello-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/regrello/security/regrello-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regrello-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/legal/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/regrello/about/
- group: company
  title: ''
  type: Website
  url: https://www.regrello.com/
- group: start
  title: ''
  type: Login
  url: https://app.regrello.com/
- group: commercial
  href: https://artifacts.apis.io/regrello/terms/regrello-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/regrello-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/regrello/compliance/regrello-compliance.yml
  title: ''
  type: Attestations
  url: compliance/regrello-compliance.yml
- group: other
  href: https://artifacts.apis.io/regrello/eligibility/regrello-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/regrello-eligibility.yml
coverage:
  checked: '2026-11-25'
  detail: Regrello was acquired by Salesforce and every www.regrello.com path now redirects to salesforce.com/agentforce/regrello; api.regrello.com serves only the app shell and no spec, docs or MCP surface was found on any Regrello host.
  evidence:
  - status: 200
    url: https://www.regrello.com/security
  - status: 200
    url: https://api.regrello.com/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Regrello is an AI operating system for manufacturing and supply chain operations, giving teams that are stuck in email and stifled by decades-old ERPs an agentic AI platform to accelerate innovation and productivity. Its product, Agentforce Operations, orchestrates enterprise manufacturing and supply chain workflows with generative AI. Regrello was acquired by Salesforce and is backed by a16z and Bloomberg Beta. This profile currently exposes no public API, developer portal, or documentation surface; it is tracked in the API Evangelist network for its identity, security posture, and published compliance program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/regrello.png
layout: provider
modified: '2026-08-21'
name: Regrello
nav: Providers
network: true
overview: 'Regrello is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Supply Chain, Workflow Automation, and Artificial Intelligence.


  Regrello''s developer surface includes documentation and 21 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 17.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.86
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/regrello/regrello-2026-09-02T153245.png
security:
- kind: domain-security
  name: Regrello Domain Security
  slug: regrello-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Regrello Vulnerability Disclosure
  slug: regrello-vulnerability-disclosure
  summary_line: Intigriti · contact published
- kind: trust-center
  name: Regrello Trust Center
  slug: regrello-trust-center
  summary_line: SOC 2 Type 2, HIPAA, FedRAMP, FIPS 140-2, NIST 800-53
slug: regrello
tags:
- Company
- Manufacturing
- Supply Chain
- Workflow Automation
- Artificial Intelligence
- AI Agents
- Process Orchestration
website: https://www.regrello.com/
---
