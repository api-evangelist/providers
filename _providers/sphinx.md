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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://sphinx.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sphinx.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sphinx.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sphinx.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.sphinx.ai/blog/
- group: operate
  title: ''
  type: Support
  url: mailto:support@sphinx.ai
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.prod.sphinx.ai
- group: start
  title: ''
  type: Login
  url: https://dashboard.prod.sphinx.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sphinx.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sphinx.ai/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sphinx.ai
- group: auth
  href: https://artifacts.apis.io/sphinx/security/sphinx-trust-center.yml
  title: ''
  type: Compliance
  url: security/sphinx-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/sphinx/llms/sphinx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sphinx-llms.txt
- group: build
  href: https://artifacts.apis.io/sphinx/packages/sphinx-packages.yml
  title: ''
  type: Packages
  url: packages/sphinx-packages.yml
- group: build
  href: https://artifacts.apis.io/sphinx/packages/sphinx-packages.yml
  title: ''
  type: SDKs
  url: packages/sphinx-packages.yml
- group: build
  href: https://artifacts.apis.io/sphinx/cli/sphinx-cli.yml
  title: ''
  type: CLI
  url: cli/sphinx-cli.yml
- group: auth
  href: https://artifacts.apis.io/sphinx/authentication/sphinx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sphinx-authentication.yml
- group: design
  href: https://artifacts.apis.io/sphinx/conventions/sphinx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sphinx-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sphinx/security/sphinx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sphinx-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sphinx/terms/sphinx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sphinx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sphinx/privacy/sphinx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sphinx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sphinx/compliance/sphinx-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sphinx-compliance.yml
- group: other
  href: https://artifacts.apis.io/sphinx/eligibility/sphinx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sphinx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sphinx/ai-preferences/sphinx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sphinx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sphinx/data-license/sphinx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sphinx-data-license.yml
created: '2026-07-17'
description: Sphinx is an AI reliability and governance system for data and analytics that works to make AI-generated answers over enterprise data correct and auditable. Its tagline is "AI gets data wrong. Sphinx makes it right." The product pairs a data-science AI agent that lives in the code editor (a VS Code / Cursor extension, a command-line interface, and a Jupyter-native workflow) with a centralized, evolving knowledge base of business definitions and metrics, governance and role-based access controls, self-correcting accuracy that catches drift and hallucinations, and end-to-end auditability with full output lineage. Developers reach the platform through the Sphinx CLI (sphinx-ai-cli), the in-notebook Sphinx Library Python package (sphinxai) for LLM chat, embeddings, vision, and secure access to connections and secrets, and MCP for connecting external tools. Sphinx is SOC 2 Type 2 compliant with a zero data retention posture. The company raised a $9.5M seed round led by Lightspeed
  Venture Partners.
image: https://framerusercontent.com/assets/kdpSxw0VyNireeOL1RaqcMcD5A.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.prod.sphinx.ai over HTTP.
  name: Sphinx MCP Server
  slug: sphinx
modified: '2026-07-21'
name: Sphinx
nav: Providers
network: true
overview: 'Sphinx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data Science, Data Governance, and Analytics.


  Sphinx''s developer surface includes documentation, getting-started guide, engineering blog, support, signup flow, CLI, authentication, and 18 more developer resources.'
random_paper: 26
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 25.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.51
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 26.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sphinx/sphinx-2026-09-02T160420.png
security:
- kind: authentication
  name: Sphinx Authentication
  slug: sphinx-authentication
  summary_line: apiKey/http-bearer-jwt · 2 schemes
- kind: domain-security
  name: Sphinx Domain Security
  slug: sphinx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sphinx Trust Center
  slug: sphinx-trust-center
  summary_line: SOC 2 Type 2
slug: sphinx
tags:
- Company
- Artificial Intelligence
- Data Science
- Data Governance
- Analytics
- AI Agents
- Developer Tools
- Jupyter
- LLM
- Data Reliability
website: https://sphinx.ai
---
