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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Deploy a Salt AI workflow as a production HTTP API. A POST to the deployment execution endpoint accepts a workflow_input map (per input node: value + value_type such as RAW) and an optional callback U'
  name: Salt AI Workflow Deployment API
  slug: salt-ai-workflow-deployment-api
artifact_total: 3
asyncapis:
- description: ''
  name: Plai Labs Execution Webhook
  slug: plai-labs-execution-webhook
common:
- group: company
  title: ''
  type: Website
  url: https://www.salt.ai/
- group: auth
  href: https://artifacts.apis.io/plai-labs/security/plai-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plai-labs-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.salt.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.salt.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.salt.ai/deployments/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.salt.ai/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://www.salt.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.salt.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.salt.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.salt.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salt.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salt.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plailabs
- group: design
  href: https://artifacts.apis.io/plai-labs/asyncapi/plai-labs-execution-webhook.yml
  title: ''
  type: Webhooks
  url: asyncapi/plai-labs-execution-webhook.yml
- group: design
  href: https://artifacts.apis.io/plai-labs/conventions/plai-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plai-labs-conventions.yml
- group: agent
  href: https://artifacts.apis.io/plai-labs/llms/plai-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plai-labs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/plai-labs/terms/plai-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plai-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plai-labs/privacy/plai-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plai-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plai-labs/eligibility/plai-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plai-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/plai-labs/ai-preferences/plai-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/plai-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/plai-labs/data-license/plai-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plai-labs-data-license.yml
created: '2026-07-17'
description: Plai Labs is the a16z-backed venture founded by ex-MySpace leaders Aber Whitcomb and Jim Benedetto (with Chris DeWolfe); its plailabs.com domain now redirects to Salt AI (salt.ai), the team's enterprise AI platform. Salt AI is a visual plus full-code AI workflow platform positioned as "Contextual AI for Regulated Enterprise" that deploys governed, auditable, model-agnostic AI workflows inside a customer's own infrastructure (behind the firewall, zero public data egress to external model providers, immutable audit trails) for life sciences, financial services, energy, and public-sector customers. Workflows built in the Salt visual builder can be deployed as production HTTP APIs that execute asynchronously and return their results via a webhook callback to a caller-supplied URL.
image: https://framerusercontent.com/images/hzTNjbzAvRgyFTtaOqS9rM94NI.png
layout: provider
modified: '2026-07-20'
name: Plai Labs
nav: Providers
network: true
overview: 'Plai Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Workflows, Agents, and LLM.


  The Plai Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Plai Labs'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, and 15 more developer resources.'
random_paper: 5
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 33.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.12
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 33.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plai-labs/plai-labs-2026-09-02T151353.png
security:
- kind: domain-security
  name: Plai Labs Domain Security
  slug: plai-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plai-labs
tags:
- Company
- Artificial Intelligence
- AI Workflows
- Agents
- LLM
- Enterprise
- Regulated Industries
- Life Sciences
- Workflow Automation
- No-Code
website: https://www.salt.ai/
---
