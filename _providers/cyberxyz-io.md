---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 177
  human_in_the_loop: 21
  name: CyberXYZ Agentic Access
  operation_count: 382
  slug: cyberxyz-io-agentic-access
  summary_line: 382 operations · 177 acting · 21 human-in-the-loop
api_count: 2
apis:
- description: 'Hosted Model Context Protocol server that lets AI coding agents (Claude Code, Cursor, VS Code, Codex, Gemini CLI) ask CyberXYZ whether a package, advisory or AI model is safe before adding it. Public '
  name: xyz MCP by CyberXYZ
  slug: xyz-mcp
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Access Reviews API from CyberXYZ, for access reviews.
  name: CyberXYZ Access Reviews API
  slug: cyberxyz-io-access-reviews-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Admin - AI Model API usage API from CyberXYZ, for admin - ai model api usage.
  name: CyberXYZ Admin - AI Model API usage API
  slug: cyberxyz-io-admin-ai-model-api-usage-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Admin - AI Model shadow signals API from CyberXYZ, for admin - ai model shadow signals.
  name: CyberXYZ Admin - AI Model shadow signals API
  slug: cyberxyz-io-admin-ai-model-shadow-signals-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Admin - Analytics API from CyberXYZ, for admin - analytics.
  name: CyberXYZ Admin - Analytics API
  slug: cyberxyz-io-admin-analytics-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Admin - API Keys API from CyberXYZ, for admin - api keys.
  name: CyberXYZ Admin - API Keys API
  slug: cyberxyz-io-admin-api-keys-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Admin - Audit Logs API from CyberXYZ, for admin - audit logs.
  name: CyberXYZ Admin - Audit Logs API
  slug: cyberxyz-io-admin-audit-logs-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Admin Dashboard API from CyberXYZ, for admin dashboard.
  name: CyberXYZ Admin Dashboard API
  slug: cyberxyz-io-admin-dashboard-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Admin - Detection Ops API from CyberXYZ, for admin - detection ops.
  name: CyberXYZ Admin - Detection Ops API
  slug: cyberxyz-io-admin-detection-ops-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Admin - Detection Review API from CyberXYZ, for admin - detection review.
  name: CyberXYZ Admin - Detection Review API
  slug: cyberxyz-io-admin-detection-review-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Admin - Organizations API from CyberXYZ, for admin - organizations.
  name: CyberXYZ Admin - Organizations API
  slug: cyberxyz-io-admin-organizations-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Admin - Users API from CyberXYZ, for admin - users.
  name: CyberXYZ Admin - Users API
  slug: cyberxyz-io-admin-users-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The AI Models (HuggingFace) API from CyberXYZ, for ai models (huggingface).
  name: CyberXYZ AI Models (HuggingFace) API
  slug: cyberxyz-io-ai-models-huggingface-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The AI Models (HuggingFace) - partner feedback API from CyberXYZ, for ai models (huggingface) - partner feedback.
  name: CyberXYZ AI Models (HuggingFace) - partner feedback API
  slug: cyberxyz-io-ai-models-huggingface-partner-feedback-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Attack Campaigns API from CyberXYZ, for attack campaigns.
  name: CyberXYZ Attack Campaigns API
  slug: cyberxyz-io-attack-campaigns-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Authentication API from CyberXYZ, for authentication.
  name: CyberXYZ Authentication API
  slug: cyberxyz-io-authentication-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Billing API from CyberXYZ, for billing.
  name: CyberXYZ Billing API
  slug: cyberxyz-io-billing-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Blocked Packages API from CyberXYZ, for blocked packages.
  name: CyberXYZ Blocked Packages API
  slug: cyberxyz-io-blocked-packages-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The CLI Login API from CyberXYZ, for cli login.
  name: CyberXYZ CLI Login API
  slug: cyberxyz-io-cli-login-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Customer Package Inventory API from CyberXYZ, for customer package inventory.
  name: CyberXYZ Customer Package Inventory API
  slug: cyberxyz-io-customer-package-inventory-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The dependencies API from CyberXYZ, for dependencies.
  name: CyberXYZ Dependencies API
  slug: cyberxyz-io-dependencies-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Dependency Graph API from CyberXYZ, for dependency graph.
  name: CyberXYZ Dependency Graph API
  slug: cyberxyz-io-dependency-graph-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The deploy-canary API from CyberXYZ, for deploy-canary.
  name: CyberXYZ Deploy Canary API
  slug: cyberxyz-io-deploy-canary-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The disputes API from CyberXYZ, for disputes.
  name: CyberXYZ Disputes API
  slug: cyberxyz-io-disputes-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The invitations API from CyberXYZ, for invitations.
  name: CyberXYZ Invitations API
  slug: cyberxyz-io-invitations-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Logs API from CyberXYZ, for logs.
  name: CyberXYZ Logs API
  slug: cyberxyz-io-logs-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Machines API from CyberXYZ, for machines.
  name: CyberXYZ Machines API
  slug: cyberxyz-io-machines-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Malicious Packages API from CyberXYZ, for malicious packages.
  name: CyberXYZ Malicious Packages API
  slug: cyberxyz-io-malicious-packages-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The MCP OAuth API from CyberXYZ, for mcp oauth.
  name: CyberXYZ MCP OAuth API
  slug: cyberxyz-io-mcp-oauth-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The MFA API from CyberXYZ, for mfa.
  name: CyberXYZ MFA API
  slug: cyberxyz-io-mfa-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Notifications API from CyberXYZ, for notifications.
  name: CyberXYZ Notifications API
  slug: cyberxyz-io-notifications-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Notifications Dashboard API from CyberXYZ, for notifications dashboard.
  name: CyberXYZ Notifications Dashboard API
  slug: cyberxyz-io-notifications-dashboard-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Notifications v2 API from CyberXYZ, for notifications v2.
  name: CyberXYZ Notifications v2 API
  slug: cyberxyz-io-notifications-v2-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Organization Admin API from CyberXYZ, for organization admin.
  name: CyberXYZ Organization Admin API
  slug: cyberxyz-io-organization-admin-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Package Explorer API from CyberXYZ, for package explorer.
  name: CyberXYZ Package Explorer API
  slug: cyberxyz-io-package-explorer-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Package Safety Proxy API from CyberXYZ, for package safety proxy.
  name: CyberXYZ Package Safety Proxy API
  slug: cyberxyz-io-package-safety-proxy-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Packages API from CyberXYZ, for packages.
  name: CyberXYZ Packages API
  slug: cyberxyz-io-packages-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The public API from CyberXYZ, for public.
  name: CyberXYZ Public API
  slug: cyberxyz-io-public-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The public-checker API from CyberXYZ, for public-checker.
  name: CyberXYZ Public Checker API
  slug: cyberxyz-io-public-checker-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Scan Jobs API from CyberXYZ, for scan jobs.
  name: CyberXYZ Scan Jobs API
  slug: cyberxyz-io-scan-jobs-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Scans API from CyberXYZ, for scans.
  name: CyberXYZ Scans API
  slug: cyberxyz-io-scans-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The SOC 2 API from CyberXYZ, for soc 2.
  name: CyberXYZ SOC 2 API
  slug: cyberxyz-io-soc-2-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Social Login API from CyberXYZ, for social login.
  name: CyberXYZ Social Login API
  slug: cyberxyz-io-social-login-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The SSO (SAML 2.0) API from CyberXYZ, for sso (saml 2.0).
  name: CyberXYZ SSO (SAML 2.0) API
  slug: cyberxyz-io-sso-saml-2-0-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The System API from CyberXYZ, for system.
  name: CyberXYZ System API
  slug: cyberxyz-io-system-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The System Scanning API from CyberXYZ, for system scanning.
  name: CyberXYZ System Scanning API
  slug: cyberxyz-io-system-scanning-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Threat Hunting & DFIR API from CyberXYZ, for threat hunting & dfir.
  name: CyberXYZ Threat Hunting & DFIR API
  slug: cyberxyz-io-threat-hunting-dfir-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The user API from CyberXYZ, for user.
  name: CyberXYZ User API
  slug: cyberxyz-io-user-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The User Invitations API from CyberXYZ, for user invitations.
  name: CyberXYZ User Invitations API
  slug: cyberxyz-io-user-invitations-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The User Onboarding API from CyberXYZ, for user onboarding.
  name: CyberXYZ User Onboarding API
  slug: cyberxyz-io-user-onboarding-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The User Profile API from CyberXYZ, for user profile.
  name: CyberXYZ User Profile API
  slug: cyberxyz-io-user-profile-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The VSCode Extension API from CyberXYZ, for vscode extension.
  name: CyberXYZ VSCode Extension API
  slug: cyberxyz-io-vscode-extension-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Vulnerabilities API from CyberXYZ, for vulnerabilities.
  name: CyberXYZ Vulnerabilities API
  slug: cyberxyz-io-vulnerabilities-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Watched Packages API from CyberXYZ, for watched packages.
  name: CyberXYZ Watched Packages API
  slug: cyberxyz-io-watched-packages-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The WebAuthn API from CyberXYZ, for webauthn.
  name: CyberXYZ Web Authn API
  slug: cyberxyz-io-webauthn-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The XDR/SIEM Integrations API from CyberXYZ, for xdr/siem integrations.
  name: CyberXYZ XDR/SIEM Integrations API
  slug: cyberxyz-io-xdr-siem-integrations-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The XYZ advisories API from CyberXYZ, for xyz advisories.
  name: CyberXYZ XYZ advisories API
  slug: cyberxyz-io-xyz-advisories-api
- baseURL: https://api.cyberxyz.io
  baseurl_source: declared
  description: The Zero-Day Analysis API from CyberXYZ, for zero-day analysis.
  name: CyberXYZ Zero-Day Analysis API
  slug: cyberxyz-io-zero-day-analysis-api
artifact_total: 78
asyncapis:
- description: ''
  name: Cyberxyz Io Webhooks
  slug: cyberxyz-io-webhooks
common:
- group: build
  href: https://artifacts.apis.io/cyberxyz-io/integrations/cyberxyz-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cyberxyz-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/cyberxyz-io/agentic-access/cyberxyz-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cyberxyz-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cyberxyz-io/plans/cyberxyz-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cyberxyz-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cyberxyz-io/rules/cyberxyz-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cyberxyz-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cyberxyz-io/json-ld/cyberxyz-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cyberxyz-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cyberxyz-io/vocabulary/cyberxyz-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cyberxyz-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cyberxyz-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cyberxyz-io/asyncapi/cyberxyz-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cyberxyz-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cyberxyz-io/data-model/cyberxyz-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cyberxyz-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/cyberxyz-io/cli/cyberxyz-io-cli.yml
  title: ''
  type: CLI
  url: cli/cyberxyz-io-cli.yml
- group: design
  href: https://artifacts.apis.io/cyberxyz-io/conventions/cyberxyz-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cyberxyz-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://cyberxyz.io/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/cyberxyz-io/scopes/cyberxyz-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cyberxyz-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/cyberxyz-io/lifecycle/cyberxyz-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cyberxyz-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cyberxyz-io/errors/cyberxyz-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cyberxyz-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cyberxyz-io/conformance/cyberxyz-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cyberxyz-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/cyberxyz-io/overlays/cyberxyz-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cyberxyz-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cyberxyz-io/llms/cyberxyz-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cyberxyz-io-llms.txt
- group: build
  href: https://artifacts.apis.io/cyberxyz-io/mcp/cyberxyz-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cyberxyz-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cyberxyz-io/mcp/cyberxyz-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cyberxyz-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cyberxyz-io/well-known/cyberxyz-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cyberxyz-io-security.txt
- group: auth
  href: https://artifacts.apis.io/cyberxyz-io/well-known/cyberxyz-io-packages-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cyberxyz-io-packages-security.txt
- group: auth
  href: https://artifacts.apis.io/cyberxyz-io/well-known/cyberxyz-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cyberxyz-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/cyberxyz-io/well-known/cyberxyz-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cyberxyz-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cyberxyz-io/hosts/cyberxyz-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cyberxyz-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cyberxyz-io/packages/cyberxyz-io-packages.yml
  title: ''
  type: SDKs
  url: packages/cyberxyz-io-packages.yml
- group: build
  href: https://artifacts.apis.io/cyberxyz-io/packages/cyberxyz-io-packages.yml
  title: ''
  type: Packages
  url: packages/cyberxyz-io-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.cyberxyz.io`
- group: auth
  href: https://artifacts.apis.io/cyberxyz-io/authentication/cyberxyz-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cyberxyz-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://cyberxyz.io/
- group: docs
  title: ''
  type: Documentation
  url: https://cyberxyz.io/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://cyberxyz.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://cyberxyz.io/docs/quick-start
- group: company
  title: ''
  type: Blog
  url: https://cyberxyz.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://cyberxyz.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.cyberxyz.io/register
- group: start
  title: ''
  type: Login
  url: https://app.cyberxyz.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cyberxyz.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cyberxyz.io/privacy
- group: docs
  title: Guides
  type: Documentation
  url: https://cyberxyz.io/guides
- group: company
  title: ''
  type: About
  url: https://cyberxyz.io/about
- group: docs
  title: Security advisories
  type: Documentation
  url: https://cyberxyz.io/security-advisories
- group: auth
  href: https://artifacts.apis.io/cyberxyz-io/security/cyberxyz-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cyberxyz-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cyberxyz-io/security/cyberxyz-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyberxyz-io-domain-security.yml
created: '2026-12-24'
description: CyberXYZ is a software supply-chain security company that checks open-source packages, editor extensions and AI models before they are installed. Its products include CyberXYZ Proxy (an install firewall for npm, PyPI, Go, NuGet and cargo), CyberXYZ Gate (a CI/CD dependency gate), xyz Scanner (the xyz CLI), xyz for VS Code, and xyz MCP, a hosted and local Model Context Protocol server that gives AI coding agents package verdicts. The XYZ Vulnerability API at api.cyberxyz.io exposes package checks, install logs, machine registration and public package, advisory and model reports.
image: https://cyberxyz.io/assets/og/default.png
json_schemas:
- name: UserResponse
  property_count: 14
  slug: cyberxyz-io-api-endpoints-org-admin-user-response
- name: APIKeyResponse
  property_count: 12
  slug: cyberxyz-io-apikey-response
- name: DecisionResponse
  property_count: 13
  slug: cyberxyz-io-decision-response
- name: ExposureRow
  property_count: 12
  slug: cyberxyz-io-exposure-row
- name: ProxyCheckResponse
  property_count: 17
  slug: cyberxyz-io-proxy-check-response
- name: ScanResult
  property_count: 17
  slug: cyberxyz-io-scan-result
jsonld:
- class_count: 120
  name: Cyberxyz Io Context
  property_count: 292
  slug: cyberxyz-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cyberxyz.io over streamable HTTP requiring OAuth; 16 tools listed.
  name: xyz MCP by CyberXYZ
  slug: cyberxyz
modified: '2026-12-24'
name: CyberXYZ
nav: Providers
network: true
overview: 'CyberXYZ publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 58 APIs, including Access Reviews API, Admin - AI Model API usage API, Admin - AI Model shadow signals API, and 55 more. Tagged areas include Company, Security, Software Supply Chain, Open Source Security, and Vulnerabilities.


  The CyberXYZ catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CyberXYZ''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: CyberXYZ Plans Pricing
  plan_count: 7
  slug: cyberxyz-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: CyberXYZ Rate Limits
  slug: cyberxyz-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: CyberXYZ API Rules
  rule_count: 52
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 8
  slug: cyberxyz-io-rules
scopes:
- name: CyberXYZ Scopes
  scope_count: 5
  slug: cyberxyz-io-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.26
      facet: regulatory
      mean: 15.1
      score: 43.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 58.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.05
  coverage:
    artifact_dirs: 29
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 69.2
    discoverability: 85.0
    operational_transparency: 16.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 57
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: CyberXYZ Authentication
  slug: cyberxyz-io-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: CyberXYZ Domain Security
  slug: cyberxyz-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CyberXYZ Vulnerability Disclosure
  slug: cyberxyz-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: check-package-before-install
  slug: cyberxyz-io-check-package-before-install
  url: https://artifacts.apis.io/cyberxyz-io/skills/cyberxyz-io-check-package-before-install.md
- name: lookup-public-reports
  slug: cyberxyz-io-lookup-public-reports
  url: https://artifacts.apis.io/cyberxyz-io/skills/cyberxyz-io-lookup-public-reports.md
- name: review-install-log
  slug: cyberxyz-io-review-install-log
  url: https://artifacts.apis.io/cyberxyz-io/skills/cyberxyz-io-review-install-log.md
slug: cyberxyz-io
tags:
- Company
- Security
- Software Supply Chain
- Open Source Security
- Vulnerabilities
- Malware Detection
- MCP
- AI Agents
- Developer Tools
- SBOM
website: https://cyberxyz.io/
---
